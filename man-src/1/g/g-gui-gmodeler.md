---
title: "g.gui.gmodeler(1)"
name: "g-gui-gmodeler"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-gmodeler/"
description: "g.gui.gmodeler – Graphical Modeler. Allows interactively creating, editing and managing models."
---

<p><i></i><b>g.gui.gmodeler</b> - Graphical Modeler. <br/> Allows interactively creating, editing and managing models.</p> <h2>KEYWORDS</h2>
<p>general, GUI, graphical modeler, workflow</p> <h2>SYNOPSIS</h2>
<p>g.gui.gmodeler g.gui.gmodeler --help g.gui.gmodeler [file=name.gxm] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>file</b>=<i>name.gxm</i></dt> 
<dd>Name of model file to be loaded</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>Graphical Modeler</b> is a <i>wxGUI</i> component which allows the user to create, edit, and manage simple and complex models using an easy-to-use interface. When performing analytical operations in GRASS, the operations are not isolated, but part of a chain of operations. Using the Graphical Modeler, a chain of processes (i.e. GRASS modules) can be wrapped into one process (i.e. model). Subsequently it is easier to execute the model later on even with slightly different inputs or parameters. <br/> Models represent a programming technique used in GRASS to concatenate single steps together to accomplish a task. It is advantageous when the user see boxes and ovals that are connected by lines and represent some tasks rather than seeing lines of coded text. The Graphical Modeler can be used as a custom tool that automates a process. Created models can simplify or shorten a task which can be run many times and it can also be easily shared with others. Important to note is that models cannot perform specified tasks that one cannot also manually perform with GRASS. It is recommended to first to develop the process manually, note down the steps (e.g. by using the <i>Copy</i> button in module dialogs) and later replicate them in model.</p>
<p>The Graphical Modeler allows you to:</p> <ul> <li>define data items (raster, vector, 3D raster maps)</li> <li>define actions (GRASS commands)</li> <li>define relations between data and action items</li> <li>define loops (e.g. map series) and conditions (if-else statements)</li> <li>define model variables</li> <li>parameterize GRASS commands</li> <li>define intermediate data</li> <li>validate and run model</li> <li>save model properties to a file (<i>GRASS Model File|*.gxm</i>)</li> <li>export model to Python script</li> <li>export model to Python script in the form of a PyWPS process</li> <li>export model to an actinia process</li> <li>export model to image file</li>
</ul> <h3>Main dialog</h3>
<p>The Graphical Modeler can be launched from the Layer Manager menu File -&gt; Graphical modeler or from the main toolbar . It’s also available as stand-alone module <i>g.gui.gmodeler</i>.</p>
<p>The main Graphical Modeler menu contains options which enable the user to fully control the model. Directly under the main menu one can find toolbar with buttons (see figure below). There are options including (1) Create new model, (2) Load model from file, (3) Save current model to file, (4) Export model to image, (5) Export model to a (Python/PyWPS/actinia) script, (6) Add command (GRASS module) to model, (7) Add data to model, (8) Manually define relation between data and commands, (9) Add loop/series to model, (10) Add comment to model, (11) Redraw model canvas, (12) Validate model, (13) Run model, (14) Manage model variables, (15) Model settings, (16) Show manual, (17) Quit Graphical Modeler.</p>
<p><i>Figure: Components of Graphical Modeler menu toolbar.</i></p>
<p>There is also a lower menu bar in the Graphical modeler dialog where one can manage model items, visualize commands, add or manage model variables, define default values and descriptions. The Script editor dialog window allows seeing and exporting workflows as basic Python scripts, as PyWPS scripts, or as actinia processes. The rightmost tab of the bottom menu is automatically triggered when the model is activated and shows all the steps of running GRASS modeler modules; in the case some errors occur in the calculation process, they are are written at that place. <br/> <i>Figure: Lower Graphical Modeler menu toolbar.</i> <i></i></p> <h3>Components of models</h3>
<p>The workflow is usually established from four types of diagrams. Input and derived model data are usually represented with oval diagrams. This type of model elements stores path to specific data on the user’s disk. It is possible to insert vector data, raster data, database tables, etc. The type of data is clearly distinguishable in the model by its color. Different model elements are shown in the figures below.</p> <ul> <li>(A) raster data:</li> <li>(B) relation:</li> <li>(C) GRASS module:</li> <li>(D) loop:</li> <li>(E) database table:</li> <li>(F) 3D raster data:</li> <li>(G) vector data:</li> <li>(H) disabled GRASS module:</li> <li>(I) comment:</li>
</ul><p><br/>
<i>Figure: A model to perform unsupervised classification using MLC</i> <i>(i.maxlik) and SMAP (i.smap).</i> <i></i></p><p>Another example: <br/> <i>Figure: A model to perform estimation of average annual soil loss</i> <i>caused by sheet and rill erosion using The Universal Soil Loss</i> <i>Equation.</i></p>
<p>Example as part of landslide prediction process: <br/> <i>Figure: A model to create parametric maps used by geologists</i> <i>to predict landslides in the area of interest.</i></p> <h2>EXAMPLE</h2>
<p>In this example the zipcodes_wake vector data and the elev_state_500m raster data from the North Carolina sample dataset (original raster and vector data) are used to calculate average elevation for every zone. The important part of the process is the Graphical Modeler, namely its possibilities of process automation.</p> <h3>The workflow shown as a series of commands</h3>
<p>In the command console the procedure looks as follows: <br/>
</p>
<pre># input data import
r.import input=elev_state_500m.tif output=elevation
v.import input=zipcodes_wake.shp output=zipcodes_wake
# computation region settings
g.region vector=zipcodes_wake
# raster statistics (average values), upload to vector map table calculation
v.rast.stats -c map=zipcodes_wake raster=elevation column_prefix=rst method=average
# univariate statistics on selected table column for zipcode map calculation
v.db.univar map=zipcodes_wake column=rst_average
# conversion from vector to raster layer (due to result presentation)
v.to.rast input=zipcodes_wake output=zipcodes_avg use=attr attribute_column=rst_average
# display settings
r.colors -e map=zipcodes_avg color=bgyr
d.mon start=wx0 bgcolor=white
d.barscale style=arrow_ends color=black bgcolor=white fontsize=10
d.rast map=zipcodes_avg bgcolor=white
d.vect map=zipcodes_wake type=boundary color=black
d.northarrow style=1a at=85.0,15.0 color=black fill_color=black width=0 fontsize=10
d.legend raster=zipcodes_avg lines=50 thin=5 labelnum=5 color=black fontsize=10
</pre> <h3>Defining the workflow in the Graphical Modeler</h3>
<p>To start performing above steps as an automatic process with the Graphical Modeler press the icon or type <i>g.gui.gmodeler</i>. The simplest way of inserting elements is by adding the complete GRASS command to the Command field in the GRASS command dialog (see figure below). With full text search one can do faster module hunting. Next, the label and the command can be added. In case that only a module name is inserted, after pressing the <i>Enter</i> button, the module dialog window is displayed and it is possible to set all of the usual module options (parameters and flags).</p>
<p><i>Figure: Dialog for adding GRASS commands to model.</i></p> <h3>Managing model parameters</h3>
<p>All used modules can be parameterized in the model. That causes launching the dialog with input options for model after the model is run. In this example, input layers (zipcodes_wake vector map and elev_state_500m raster map) are parameterized. Parameterized elements show their diagram border slightly thicker than those of unparameterized elements. <br/> <i>Figure: Model parameter settings.</i></p>
<p>The final model, the list of all model items, and the Script editor window with <i>Save</i> and <i>Run</i> option are shown in the figures below. <br/> <i>Figure: A model to perform average statistics for zipcode zones.</i> <br/>
</p>
<p><i>Figure: Items with Script editor window.</i></p>
<p>For convenience, this model for the Graphical Modeler is also available for download here.</p>
<p>The model is run by clicking the <i>Run</i> button . When all inputs are set, the results can be displayed as shown in the next Figure: <br/> <i>Figure: Average elevation for ZIP codes using North Carolina sample dataset as</i> <i>an automatic calculation performed by Graphical Modeler.</i></p> <h3>Managing model properties</h3>
<p>When the user wants to run the model again with the same data or the same names, it is necessary to use --overwrite option. It will cause maps with identical names to be overwritten. Instead of setting it for every module separately it is handy to change the Model Property settings globally. This dialog includes also metadata settings, where model name, model description and author(s) of the model can be specified. <br/> <i>Figure: Model properties.</i></p> <h3>Defining variables</h3>
<p>Another useful trick is the possibility to set variables. Their content can be used as a substitute for other items. Value of variables can be values such as raster or vector data, integer, float, string value or they may constitute some region, mapset, file or direction data type. Then it is not necessary to set any parameters for input data. The dialog with variable settings is automatically displayed after the model is run. So, instead of model parameters (e.g. r.import a v.import, see the Figure <i>Run model dialog</i> above) there are Variables. <br/> <i>Figure: Model with variable inputs.</i></p>
<p>The key point is enclosing the substituting variable into %{...} and setting the value in the Variables dialog. For example, in the case of a model variable raster that points to an input file path and which value is required to be used as one of inputs for a particular model, it should be specified in the Variables dialog with its respective name (raster), data type, default value and description. Then it should be set in the module dialog as input called %{raster}. <br/> <i>Figure: Example of raster file variable settings.</i> <br/> <i>Figure: Example of raster file variable usage.</i></p> <h3>Saving the model file</h3>
<p>Finally, the model settings can be stored as a GRASS Model file with *.gxm extension. The advantage is that it can be shared as a reusable workflow that may be run also by other users with different data.</p>
<p>For example, this model can later be used to calculate the average precipitation for every administrative region in Slovakia using the precip raster data from Slovakia precipitation dataset and administration boundaries of Slovakia from Slovak Geoportal (only with a few clicks).</p> <h3>Handling intermediate data</h3>
<p>There can be some data in a model that did not exist before the process and that it is not worth it to maintain after the process executes. They can be described as being Intermediate by single clicking using the right mouse button, see figure below. All such data should be deleted following model completion. The boundary of intermediate component is dotted line. <br/> <i>Figure: Usage and definition of intermediate data in model.</i></p> <h3>Using the Script editor</h3>
<p>By using the Script editor in the Graphical Modeler, the user can add Python code and then run it with <i>Run</i> button or just save it as a Python script *.py. The result is shown in the Figure below: <br/> <i>Figure: Script editor in the wxGUI Graphical Modeler.</i> The second option in the <i>Script type</i> combobox exports a PyWPS script instead of a basic Python one. A PyWPS process based on the model will be generated then; for the PyWPS script, the <i>Run</i> button is disabled as users are expected to include this script in their web processing service and not to run it on itself. <br/> <i>Figure: Script editor in the wxGUI Graphical Modeler - set to PyWPS.</i> The third option in the <i>Script type</i> combobox exports an actinia process chain (non-parameterized model) or an actinia template (parameterized model). An actinia JSON based on the model will be generated then; as for the PyWPS script, the <i>Run</i> button is disabled as users are expected to include this JSON in their web processing service and not to run it on itself. <br/> <i>Figure: Script editor in the wxGUI Graphical Modeler - set to actinia.</i></p>
<p>By default GRASS script package API is used (grass.script.core.run_command()). This can be changed in the settings. Alternatively also PyGRASS API is supported (grass.pygrass.modules.Module).</p> <h3>Defining loops</h3>
<p>In the example below the MODIS MOD13Q1 (NDVI) satellite data products are used in a loop. The original data are stored as coded integer values that need to be multiplied by the value 0.0001 to represent real <i>ndvi values</i>. Moreover, GRASS provides a predefined color table called ndvi to represent <i>ndvi data</i>. In this case it is not necessary to work with every image separately. <br/> The Graphical Modeler is an appropriate tool to process data in an effective way using loop and variables (%{map} for a particular MODIS image in mapset and %{ndvi} for original data name suffix). After the loop component is added to model, it is necessary to define series of maps with required settings of map type, mapset, etc. <br/> <i>Figure: MODIS data representation in GRASS after Graphical Modeler usage.</i></p>
<p>When the model is supplemented by all of modules, these modules should be ticked in the boxes of loop dialog. The final model and its results are shown below. <br/> <i>Figure: Model with loop.</i></p>
<p><i>Figure: MODIS data representation in GRASS after Graphical Modeler usage.</i></p>
<p>The steps to enter in the command console of the Graphical Modeler would be as follows: <br/>
</p>
<pre># note that the white space usage differs from the standard command line usage
# rename original image with preselected suffix
g.rename raster = %{map},%{map}.%{ndvi}
# convert integer values
r.mapcalc expression = %{map} = %{map}.%{ndvi} * 0.0001
# set color table appropriate for nvdi data
r.colors = map = %{map} color = ndvi
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p>See also selected user models available from GRASS Addons repository.</p>
<p>See also the wiki page (especially various video tutorials).</p> <h2>AUTHORS</h2>
<p>Martin Landa, GeoForAll Lab, Czech Technical University in Prague, Czech Republic <br/> PyWPS support by Ondrej Pesek, GeoForAll Lab, Czech Technical University in Prague, Czech Republic <br/> Various manual improvements by Ludmila Furkevicova, Slovak University of Technology in Bratislava, Slovak Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Graphical Modeler source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
