import glob
import os


if __name__ == '__main__':

    files = glob.glob('./EnTK-meeting-*')
    d = {'Jan': '01','Feb': '02','Mar': '03','Apr': '04','May': '05','Jun': '06',
         'Jul': '07','Aug': '08','Sep': '09','Oct': '10','Nov': '11','Dec': '12'}
    for f in files:
        oname = os.path.basename(f).split('-')
        nname = '-'.join(oname[:5] + [d[oname[5]]] + [oname[-1]])
        os.rename(f,nname)