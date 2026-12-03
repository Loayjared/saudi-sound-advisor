"""Room math for venue-acoustics. Usage: python room_math.py LENGTH WIDTH [HEIGHT] [FARTHEST_SEAT_M]"""
import sys, math
def main(a):
    v=[float(x) for x in a]
    if len(v)<2: print(__doc__); return
    L,W=v[0],v[1]; H=v[2] if len(v)>2 and v[2]>0 else None; far=v[3] if len(v)>3 else None
    print(f"Area: {L*W:.1f} m2" + (f", volume: {L*W*H:.0f} m3" if H else ""))
    for n,d in (("length",L),("width",W),("height",H)):
        if d: print(f"Axial mode ({n}): {343/(2*d):.0f} Hz")
    if H: print("Dolby up-firing ceiling: " + ("OK (2.3 to 3.7 m)" if 2.3<=H<=3.7 else "outside 2.3 to 3.7 m, up-firing of limited value"))
    if far: print(f"Free-field level drop at {far} m vs 1 m: {20*math.log10(far):.1f} dB (indoors usually less)")
main(sys.argv[1:])
