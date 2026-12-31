---

title: "v_sim(1)"
name: "v_sim"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v_sim/"
description: "v_sim – a GTK program for 3D visualisation of atomic systems"
---

<p>v_sim – a GTK program for 3D visualisation of atomic systems</p> <h2>SYNOPSIS</h2>
<p>v_sim [-e file ] [-r file ] [-h ] [-g &lt;w&gt;x&lt;h&gt; ] [-s file ] [-m id ] [-a ] [-c {file,property#propName} ] [-u l:m:n ] [-d id ] [-t x:y:z ] [-q a:b:c ] [-x x:y:z ] [-p file ] [-f {file,.} ] [-v v[:v] ] [-i file ] [-b id[:id] ] [--log-scale id ] [-n val ] [--color-iso-lines [R:G:B] or auto ] [--fit-to-box val ] [--bg-image file ] [-o id=value ] [-w mode ] [--i-set i ] [--value-file file ] [--map-precision prec ] [--map-clamp min:max or auto ] [--color-clamp col#min:max or auto ] [--scaling-column id ] [--diff-from file ] [--phonon-mode mode ] [--time-offset offset ] [--phonon-amplitude ampl ] [ fileToRender ]</p><p>This manual page documents briefly the v_sim commands. It is a software to visualise atomic structures with OpenGl rendering.</p><h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<p>A complete list of options is included below.</p>

<dl> 
<dt><b>-e, --export file (from v3.0.0)</b></dt> 
<dd>make an image from the fileToRender argument. The format is specified through the extension of the argument or by the -o fileFormatId=id option (get the id of available file formats with -o list).  </dd> 
<dt><b>-r, --resources file (from v3.4.0)</b></dt> 
<dd>load the given resources file on startup instead of looking for a valid resources file in the standard locations.  </dd> 
<dt><b>-h, --help (from v3.0.0)</b></dt> 
<dd>show this little help.  </dd> 
<dt><b>-g, --geometry &lt;w&gt;x&lt;h&gt; (from v3.0.0)</b></dt> 
<dd>specify the size of the rendering window, the size argument must have the following format: &lt;width&gt;x&lt;height&gt; with positive non null values. (Default value: 600x600)  </dd> 
<dt><b>-s, --spin-file file (from v3.1.0)</b></dt> 
<dd>use the given argument as a spin indicator. If this option is used, V_Sim switches automatically to spin rendering whatever method is specified in the parameter file.  </dd> 
<dt><b>-m, --hiding-mode id (from v3.2.0)</b></dt> 
<dd>policy used to show or not null modulus spins possible values are positives. (Default value: 0)  </dd> 
<dt><b>-a, --spin-and-atomic (from v3.3.0)</b></dt> 
<dd>always draws atomic rendering on node position in addition to spin rendering.  </dd> 
<dt><b>-c, --colorize {file,property#propName} (from v3.1.0)</b></dt> 
<dd>the argument fileToRender must be called, then the given file of the option is used to colorize the elements. If argument is starting with 'property#', colorization data are taken from node property propName.  </dd> 
<dt><b>-u, --use-column l:m:n (from v3.1.0)</b></dt> 
<dd>it specifies the columns to use from the data file for the three colour channels [l;m;n]. Columns are counted from 1. Use -3, -2, -1 and 0 to use the special values, constant 1, coord. x, coord. y, and coord. z, respectively.  </dd> 
<dt><b>-d, --color-preset id (from v3.1.0)</b></dt> 
<dd>this option can be used with the '--colorize' one or the '--build-map' one. It chooses a preset color scheme. The id argument is an integer that corresponds to a defined color shade (ranging from 0).  </dd> 
<dt><b>-t, --translate x:y:z (from v3.3.0)</b></dt> 
<dd>a file must be loaded. It applies the given translations to the loaded file. The units are those of the file. This is available for periodic file formats only.  </dd> 
<dt><b>-q, --box-translate a:b:c (from v3.8.0)</b></dt> 
<dd>a file must be loaded. It applies the given translations to the loaded file. The translation is applied along box axis, normalised to 1. This is available for periodic file formats only.  </dd> 
<dt><b>-x, --expand x:y:z (from v3.4.0)</b></dt> 
<dd>a file must be loaded. It applies the given expansion to the loaded file. The values are given in box coordinates. This is available for periodic file formats only.  </dd> 
<dt><b>-p, --planes file (from v3.2.0)</b></dt> 
<dd>the argument fileToRender must be called, then the given file of the option is parsed as a list of planes and they are rendered.  </dd> 
<dt><b>-f, --scalar-field {file,.} (from v3.3.0)</b></dt> 
<dd>the argument fileToRender must be called, then the given file of the option is parsed as a scalar field and loaded. Use '.' as a special value to reuse the main filename.  </dd> 
<dt><b>-v, --iso-values v[:v] (from v3.3.0)</b></dt> 
<dd>must be used with the '--scalar-field' option, then the given surfaces are built and rendered. If a name is appended to a value using '#' as a separator, this name is used as the name for the iso-surface (i.e. 0.25#Blue). Use specific value 'auto' to compute isosurfaces at half max and min value.  </dd> 
<dt><b>-i, --iso-surfaces file (from v3.2.0)</b></dt> 
<dd>the argument fileToRender must be given, then the given file of the option is parsed and surfaces are rendered.  </dd> 
<dt><b>-b, --build-map id[:id] (from v3.4.0)</b></dt> 
<dd>the argument fileToRender must be given, as the '--planes', '--color-preset' and '--scalar-field' options used, then the given plane 'id' is replaced by a coloured map using given scalar field and shade. 'id' ranges from 0. If several ids are given, several maps are built.  </dd> 
<dt><b>--log-scale id (from v3.4.0)</b></dt> 
<dd>select the scaling method to use with gradients (0: linear, 1: log scaled and 2 is zero-centred log scale), default is linear scale.  </dd> 
<dt><b>-n, --n-iso-lines val (from v3.4.0)</b></dt> 
<dd>when positive, val isolines are plotted on the coloured map.  </dd> 
<dt><b>--color-iso-lines [R:G:B] or auto (from v3.5.0)</b></dt> 
<dd>when given, generated iso-lines are colourised [R:G:B] or auto with the values. The specific value 'auto' will produced iso-lines in inversed colours. (Default value: [0:0:0])  </dd> 
<dt><b>--fit-to-box val (from v3.3.0)</b></dt> 
<dd>if val is not TRUE, the surfaces use their own bounding box. (Default value: TRUE)  </dd> 
<dt><b>--bg-image file (from v3.4.0)</b></dt> 
<dd>draw the given image on the background.  </dd> 
<dt><b>-o, --option id=value (from v3.3.0)</b></dt> 
<dd>this is a generic way to give extended option. to V_Sim. As much as -o can be used. Each one store a key and its value (boolean, integer or float).  </dd> 
<dt><b>-w, --window-mode mode (from v3.5.0)</b></dt> 
<dd>used to choose the windowing mode. By default the command panel and the rendering window are separated. In the 'oneWindow' mode they are joined. In the 'renderOnly' mode, the command panel is not used. (Default value: classic)  </dd> 
<dt><b>--i-set i (from v3.5.0)</b></dt> 
<dd>this flag is used to choose the id of the loaded file if the format has support for multiple ids in one file (see XYZ format or -posi.d3 ones). (Default value: 0)  </dd> 
<dt><b>--value-file file (from v3.5.0)</b></dt> 
<dd>specify an XML file with some value information for V_Sim, like a list of planes, highlighted nodes... It replaces and extend the previous --planes option.  </dd> 
<dt><b>--map-precision prec (from v3.5.0)</b></dt> 
<dd>Give the precision in percent to render the coloured map. (Default value: 100)  </dd> 
<dt><b>--map-clamp min:max or auto (from v3.6.0)</b></dt> 
<dd>Set the minimum and maximum values for the coloured map rendering. (Default value: auto)  </dd> 
<dt><b>--color-clamp col#min:max or auto (from v3.7.0)</b></dt> 
<dd>Range to adjust values into for colourisation. col specifiesthe column to apply the range to. Use -2, -1 and 0 for x, yand z directions respectively. (Default value: auto)  </dd> 
<dt><b>--scaling-column id (from v3.7.0)</b></dt> 
<dd>used with a data file (see -c), it specifies the column id to be used to scale the nodes.  </dd> 
<dt><b>--diff-from file (from v3.8.0)</b></dt> 
<dd>Compute the geometric difference between load file and this argument.  </dd> 
<dt><b>--phonon-mode mode (from v3.8.0)</b></dt> 
<dd>Load the given phonon mode. (Default value: 0)  </dd> 
<dt><b>--time-offset offset (from v3.8.0)</b></dt> 
<dd>Displace nodes according to phonons at the given reduced time in [0;1]. (Default value: 0)  </dd> 
<dt><b>--phonon-amplitude ampl (from v3.8.0)</b></dt> 
<dd>Maximum displacement for phonons. (Default value: 1.)  </dd>
</dl> <h2>FILES</h2>
<p><i>/usr/share/v_sim/v_sim.res</i> specify all rendering informations from position of the camera to colour of the elements. <br/> <i>/usr/share/v_sim/v_sim.par</i> specify all interface and non-rendering options such as the positions of the panels. <br/> <i>~/$XDG_CONFIG_DIR/v_sim</i> a directory where overloading <b>v_sim.res</b> and <b>v_sim.par</b> can be put.</p> <h2>AUTHOR</h2>
<p>V_Sim was written by Luc Billard, Damien Caliste, Olivier D'Astier Aurélien Lherbier, Jérémy Blanc, Simon Planès, Thomas Jourdan and Yoann Ratao.</p>
<p>This manual page was written by Damien Caliste &lt;damien.caliste@cea.fr&gt;.</p>
