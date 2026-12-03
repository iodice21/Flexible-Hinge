# Save by m2alfano on 2026_09_29-12.35.02; build 2025 2024_09_20-09.00.46 RELr427 198590
from part import *
from material import *
from section import *
from assembly import *
from step import *
from interaction import *
from load import *
from mesh import *
from optimization import *
from job import *
from sketch import *
from visualization import *
from connectorBehavior import *

# addeded for the script
# the following imports the operating-system module
# it provides functions for interacting with files, directories, paths, etc.
import os
# ==========
# this is needed to create and make available tabular files
import csv

# ============================================================
# MODEL PARAMETERS
# ============================================================
L = 60
alpha = 0.95
beta = 0.25
W = 20
w1 = alpha*L/6 # must be less than L/6
w2 = beta*L/6
l1 = 6.5
l2 = 3.5
l3 = 6.5

p1 = (0,0)
p2 = (L/3,0)
p3 = (2*L/3,0)
p4 = (L,0)
p5 = (0,W)
p6 = (L/3,W)
p7 = (2*L/3,W)
p8 = (L,W)

x9  = L/2-w1
x10 = L/2
x11 = L/2+w2
x12 = x9
x13 = x10
x14 = x11

y9  = W/2-l1/2
y10 = W/2-l2/2
y11 = W/2-l3/2
y12 = y9+l1
y13 = y10+l2
y14 = y11+l3

p9  = (x9,y9)
p10 = (x10,y10)
p11 = (x11,y11)
p12 = (x12,y12)
p13 = (x13,y13)
p14 = (x14,y14)

RP = (L+W,W/2,0)

mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=200.0)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p1)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p2)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p3)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p4)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p5)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p6)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p7)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p8)

# coord points that control the spline as defined above
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p9)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p10)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p11)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p12)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p13)
mdb.models['Model-1'].sketches['__profile__'].Spot(point=p14)

# create a line
mdb.models['Model-1'].sketches['__profile__'].Line(point1=p6, point2=
    p5)
# Constrain the selected boundary line to remain horizontal
mdb.models['Model-1'].sketches['__profile__'].HorizontalConstraint(
    addUndoState=False, entity=
    mdb.models['Model-1'].sketches['__profile__'].geometry[2])

mdb.models['Model-1'].sketches['__profile__'].Line(point1=p5, point2=p1)
mdb.models['Model-1'].sketches['__profile__'].VerticalConstraint(addUndoState=
    False, entity=mdb.models['Model-1'].sketches['__profile__'].geometry[3])
mdb.models['Model-1'].sketches['__profile__'].PerpendicularConstraint(
    addUndoState=False, entity1=
    mdb.models['Model-1'].sketches['__profile__'].geometry[2], entity2=
    mdb.models['Model-1'].sketches['__profile__'].geometry[3])

mdb.models['Model-1'].sketches['__profile__'].Line(point1=p1, point2=p2)
mdb.models['Model-1'].sketches['__profile__'].HorizontalConstraint(
    addUndoState=False, entity=
    mdb.models['Model-1'].sketches['__profile__'].geometry[4])
mdb.models['Model-1'].sketches['__profile__'].PerpendicularConstraint(
    addUndoState=False, entity1=
    mdb.models['Model-1'].sketches['__profile__'].geometry[3], entity2=
    mdb.models['Model-1'].sketches['__profile__'].geometry[4])

# bottom spline
mdb.models['Model-1'].sketches['__profile__'].Spline(points=(p2, p9, p10, p11, p3))

mdb.models['Model-1'].sketches['__profile__'].Line(point1=p3, point2=p4)
mdb.models['Model-1'].sketches['__profile__'].HorizontalConstraint(
    addUndoState=False, entity=
    mdb.models['Model-1'].sketches['__profile__'].geometry[6])

mdb.models['Model-1'].sketches['__profile__'].Line(point1=p4, point2=p8)
mdb.models['Model-1'].sketches['__profile__'].VerticalConstraint(addUndoState=
    False, entity=mdb.models['Model-1'].sketches['__profile__'].geometry[7])
mdb.models['Model-1'].sketches['__profile__'].PerpendicularConstraint(
    addUndoState=False, entity1=
    mdb.models['Model-1'].sketches['__profile__'].geometry[6], entity2=
    mdb.models['Model-1'].sketches['__profile__'].geometry[7])

mdb.models['Model-1'].sketches['__profile__'].Line(point1=p8, point2=p7)
mdb.models['Model-1'].sketches['__profile__'].HorizontalConstraint(
    addUndoState=False, entity=
    mdb.models['Model-1'].sketches['__profile__'].geometry[8])
mdb.models['Model-1'].sketches['__profile__'].PerpendicularConstraint(
    addUndoState=False, entity1=
    mdb.models['Model-1'].sketches['__profile__'].geometry[7], entity2=
    mdb.models['Model-1'].sketches['__profile__'].geometry[8])

# top spline
mdb.models['Model-1'].sketches['__profile__'].Spline(points=(p7, p14, p13, p12, p6))


mdb.models['Model-1'].Part(dimensionality=TWO_D_PLANAR, name='Part-1', type=
    DEFORMABLE_BODY)
mdb.models['Model-1'].parts['Part-1'].BaseShell(sketch=
    mdb.models['Model-1'].sketches['__profile__'])

# the below may be not necessary
del mdb.models['Model-1'].sketches['__profile__']

# define material properties and section assignments
mdb.models['Model-1'].Material(name='Material-1')
mdb.models['Model-1'].materials['Material-1'].Elastic(table=((210000.0, 0.3), ))
mdb.models['Model-1'].HomogeneousSolidSection(material='Material-1', name=
    'Section-1', thickness=1.0)
mdb.models['Model-1'].parts['Part-1'].Set(faces=
    mdb.models['Model-1'].parts['Part-1'].faces.getSequenceFromMask(('[#1 ]', 
    ), ), name='Set-1')
mdb.models['Model-1'].parts['Part-1'].SectionAssignment(offset=0.0, 
    offsetField='', offsetType=MIDDLE_SURFACE, region=
    mdb.models['Model-1'].parts['Part-1'].sets['Set-1'], sectionName=
    'Section-1', thicknessAssignment=FROM_SECTION)


# make the assembly/instance
mdb.models['Model-1'].rootAssembly.DatumCsysByDefault(CARTESIAN)
mdb.models['Model-1'].rootAssembly.Instance(dependent=ON, name='Part-1-1', 
    part=mdb.models['Model-1'].parts['Part-1'])

# define the step
mdb.models['Model-1'].StaticStep(description='model', name='Step-1', previous=
    'Initial')

# boundary conditions
mdb.models['Model-1'].rootAssembly.Set(edges=
    mdb.models['Model-1'].rootAssembly.instances['Part-1-1'].edges.getSequenceFromMask(
    ('[#4 ]', ), ), name='Set-1')
mdb.models['Model-1'].DisplacementBC(amplitude=UNSET, createStepName='Step-1', 
    distributionType=UNIFORM, fieldName='', fixed=OFF, localCsys=None, name=
    'BC-1', region=mdb.models['Model-1'].rootAssembly.sets['Set-1'], u1=0.0, 
    u2=0.0, ur3=UNSET)

# ---------------------------------------------------------------------------
# Reference point creation
# ---------------------------------------------------------------------------
# NOTE: The following commands have been manually revised from the original
# journal-file syntax. A .jnl file typically refers to a reference point
# through an automatically assigned numerical ID (e.g. referencePoints[13]).
# Since this ID may change when the model is regenerated, relying on it would
# make the parametric script unreliable.

# Access the root assembly: the command creates the shortcut "a" to the root assembly
a = mdb.models['Model-1'].rootAssembly

# Create the reference point and store the feature returned by Abaqus
rpKEY = a.ReferencePoint(point=RP)

# Retrieve the actual reference-point object using the ID assigned by Abaqus.
# The variable 'rp' can now be used without knowing the numerical ID in advance.
rp = a.referencePoints[rpKEY.id]

# this will be useful later:
# Create a named set containing the reference point.
# This allows us to identify the same point later in the ODB
# when extracting reaction forces.
a.Set(
    name='RP_SET',
    referencePoints=(rp,)
)
# Create the MPC: copied from .jnl but replaced the referencePoints value to rp
mdb.models['Model-1'].MultipointConstraint(
    controlPoint=Region(referencePoints=(rp,)),
    csys=None,
    mpcType=LINK_MPC,
    name='MPC',
    surface=Region(
        edges=a.instances['Part-1-1'].edges.getSequenceFromMask(
            mask=('[#40 ]', ),
        )
    ),
    userMode=DOF_MODE_MPC,
    userType=0
)

# apply the displacement boundary conditions to the RP
mdb.models['Model-1'].DisplacementBC(
    amplitude=UNSET,
    createStepName='Step-1', 
    distributionType=UNIFORM,
    fieldName='',
    fixed=OFF,
    localCsys=None,
    name='U2',
    region=Region(referencePoints=(rp, )),
    u1=UNSET,
    u2=-0.5,
    ur3=UNSET
    )


# make the mesh: copied from jnl
mdb.models['Model-1'].parts['Part-1'].seedPart(deviationFactor=0.1, 
    minSizeFactor=0.1, size=0.35)
mdb.models['Model-1'].parts['Part-1'].setMeshControls(elemShape=QUAD, regions=
    mdb.models['Model-1'].parts['Part-1'].faces.getSequenceFromMask(('[#1 ]', 
    ), ))
mdb.models['Model-1'].parts['Part-1'].generateMesh()
mdb.models['Model-1'].parts['Part-1'].setElementType(elemTypes=(ElemType(
    elemCode=CPS8, elemLibrary=STANDARD), ElemType(elemCode=CPS6M, 
    elemLibrary=STANDARD)), regions=(
    mdb.models['Model-1'].parts['Part-1'].faces.getSequenceFromMask(('[#1 ]', 
    ), ), ))
mdb.models['Model-1'].rootAssembly.regenerate()


# these commands are additions needed to remove older files
##
##
jobName = 'hinge-erase'
# Delete an existing job definition from the model database
if jobName in mdb.jobs.keys():
    del mdb.jobs[jobName]

# Remove results from the previous analysis
extensions = [
    '.odb', '.dat', '.msg', '.sta',
    '.com', '.prt', '.sim', '.lck'
]

for ext in extensions:
    filename = jobName + ext
    if os.path.exists(filename):
        os.remove(filename)
# this command was added to save the .cae (which is overwritten if another analysis is made)    
mdb.saveAs(pathName='hinge_model.cae')
# run the job         
mdb.Job(atTime=None, contactPrint=OFF, description='', echoPrint=OFF, 
    explicitPrecision=SINGLE, getMemoryFromAnalysis=True, historyPrint=OFF, 
    memory=90, memoryUnits=PERCENTAGE, model='Model-1', modelPrint=OFF, name=
    'hinge-erase', nodalOutputPrecision=SINGLE, numCpus=1, numGPUs=0, queue=
    None, resultsFormat=ODB, scratch='', type=ANALYSIS, userSubroutine='', 
    waitHours=0, waitMinutes=0)
mdb.jobs['hinge-erase'].submit(consistencyChecking=OFF)


# ============================================================
# WAIT FOR ABAQUS TO FINISH
# ============================================================

# The analysis must be completed before the script can read
# the results stored in the ODB file.
mdb.jobs[jobName].waitForCompletion()


# ============================================================
# OPEN THE ABAQUS RESULTS DATABASE
# ============================================================

# Abaqus stores the analysis results in an Output DataBase (.odb).
# The name of the ODB is the job name followed by the .odb extension.
from odbAccess import openOdb
odb = openOdb(path=jobName + '.odb')

# Access the analysis step called 'Step-1'.
step = odb.steps['Step-1']

# A step contains one or more frames, representing the solution
# at different points during the analysis.
#
# In Python, [-1] means "the last item".
# Therefore, frames[-1] gives the final frame of the analysis.
frame = step.frames[-1]


# ============================================================
# MAXIMUM VON MISES STRESS IN THE MODEL
# ============================================================

# 'S' is the Abaqus field-output variable containing
# the stress results calculated during the analysis.
stressField = frame.fieldOutputs['S']

# Initialize the maximum stress.
# Since von Mises stress is non-negative, zero is a suitable
# initial value.
maxMises = 0.0

# Examine all stress values stored in the final frame.
for stressValue in stressField.values:

    # Read the von Mises stress at the current location.
    mises = stressValue.mises

    # Compare it with the largest value found so far.
    # If it is larger, update the maximum.
    if mises > maxMises:
        maxMises = mises


# ============================================================
# REACTION FORCE AT THE REFERENCE POINT
# ============================================================

# RP_SET is the set containing the reference point where the
# prescribed displacement was applied.
#
# The set was created during model definition and is also
# available in the ODB results database.
rpRegion = odb.rootAssembly.nodeSets['RP_SET']

# 'RF' is the Abaqus field-output variable containing
# reaction forces.
reactionField = frame.fieldOutputs['RF']

# The complete RF field contains reaction-force results at
# several locations. getSubset() restricts the results to
# the reference point contained in RP_SET.
reactionAtRP = reactionField.getSubset(region=rpRegion)

# RP_SET contains only one reference point, so values[0]
# accesses the reaction-force result at that point.
#
# data[0] = RF1 = reaction force in global x direction
# data[1] = RF2 = reaction force in global y direction
RF1 = reactionAtRP.values[0].data[0]
RF2 = reactionAtRP.values[0].data[1]


# ============================================================
# EFFECTIVE STIFFNESS
# ============================================================

# Vertical displacement imposed at the reference point.
prescribed_U2 = -5.0

# For a displacement-controlled analysis, an effective stiffness
# can be calculated as reaction force divided by displacement:
#
#              |RF2|
#       k = -----------
#              |U2|
#
# abs() returns the absolute value so that stiffness is positive.
stiffness = abs(RF2 / prescribed_U2)


# ============================================================
# SAVE INPUT PARAMETERS AND RESULTS TO A CSV FILE
# ============================================================

# CSV (Comma-Separated Values) is a simple table format that
# can be opened directly with Excel and later used as the
# dataset for the neural-network model.
resultsFile = 'hinge_results.csv'

# Check whether the results file already exists.
#
# This is useful because the column headings should only be
# written when the file is created for the first time.
fileExists = os.path.exists(resultsFile)


# Open the CSV file using append mode ('a').
#
# 'a' means APPEND:
# existing data are preserved and a new row is added at the end.
#
# This is important when the script is later placed inside a loop:
# each FE simulation will add one new row to the existing dataset.
# newline='' prevents the CSV module from inserting blank rows
# between consecutive simulation results.
with open(resultsFile, 'a', newline='') as csvfile:
    
    # Create an object that writes rows into the CSV file.
    writer = csv.writer(csvfile)

    # If the file did not previously exist, write the names
    # of the columns first.
    if not fileExists:

        writer.writerow([
            'w1',
            'l1',
            'l2',
            'l3',
            'Maximum_Mises_Stress',
            'RF1',
            'RF2',
            'Stiffness'
        ])

    # Write one row containing:
    #
    #   - the geometric parameters used for this FE model;
    #   - the maximum von Mises stress;
    #   - the reaction forces at the reference point;
    #   - the calculated effective stiffness.
    #
    # When the analysis is later repeated inside a loop,
    # every simulation will add another row.
    writer.writerow([
        w1,
        l1,
        l2,
        l3,
        maxMises,
        RF1,
        RF2,
        stiffness
    ])


# ============================================================
# CLOSE THE RESULTS DATABASE
# ============================================================

# Close the ODB after the required results have been extracted.
# This releases the file and avoids leaving it open when the
# next simulation is performed.
odb.close()