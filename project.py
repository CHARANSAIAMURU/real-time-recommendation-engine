from core import *
TITLE='Large-scale real-time recommendation engine'



def demo(root):
    hist={'u1':['a','b'],'u2':['a','b','c','d'],'u3':['b','c','e'],'u4':['z']}; before=recommend(hist,'u1'); hist['u1'].append('c'); after=recommend(hist,'u1'); assert before==['c','d','e'] and after==['d','e']; return {'initial_recommendations':before,'after_feedback':after,'cold_start':recommend({'new':[],**hist},'new')}
