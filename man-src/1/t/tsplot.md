---

title: "tsplot(1)"
name: "tsplot"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsplot/"
description: "tsplot – Plot several tsung logs on the same charts, for comparison purpose."
---

<p>tsplot – Plot several tsung logs on the same charts, for comparison purpose.</p> <h2>SYNOPSIS</h2>
<pre><code>tsplot [ -c configuration file ] [ -d images output directory ] [ -v verbose ] [ legend logfile ]</code></pre><h2>DESCRIPTION</h2>
<p>Tsung comes with a plotting tool using <b>gnuplot</b>, producing some graphs from the <i>tsung.log</i> file data. <b>tsplot</b> is able to plot data from several <i>tsung.log</i> files onto the same charts series, for further comparison and analyze.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
 
<dt><b>--config</b></dt> 
<dd>specifies the configuration file to use. Default is <i>http.en.plots.conf</i>.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--outdir</b></dt> 
<dd>directory where <b>tsplot</b> saves the images it produces, defaults to <i>/tmp/tsung</i>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>makes <b>tsplot</b> very verbose about what it does.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration file of <b>tsplot</b> allows one to define the plots you want to obtain, from their label to the data they will show. The configuration file adopts a <i>.ini</i> file syntax, each section defining a chart.</p>
<p><b>tsplot</b> comes with two sample configuration files, namely <i>http.plots.en.conf</i> and <i>pgsql.plots.en.conf</i>. They respectively define charts to be plotted for a <b>tsung</b> HTTP test and a <b>tsung</b> PGSQL test.</p>
<p>A <b>DEFAULT</b> section may be provided, any element configured here may then be overridden into a specific plot section.</p>
<p>Another configuration file is used by <b>tsplot</b>: the <i>tsung/stats.conf</i> one. It's used to define by type the statistics to be read into <b>tsung</b> log files, and you shouldn't need to edit it, short of adding support for new <b>tsung</b> statistics.</p>
<p>Common settings, to be found into <b>DEFAULT</b> section or any specific chart section.</p>
<dl> 
<dt><b>encoding</b></dt> 
<dd>set here the encoding used thereafter in the file, for labels and titles.</dd> 
<dt><b>dpi</b></dt> 
<dd>dpi setting of produced charts images</dd> 
<dt><b>tn_dpi</b></dt> 
<dd>dpi setting of produced charts thumbnail images</dd> 
<dt><b>imgtype</b></dt> 
<dd>type of chart image to produce, as in <i>png</i> or <i>ps</i> <p>A complete list might be obtained on the <b>python-matplotlib</b> website, http://matplotlib.sourceforge.net/</p> </dd> 
<dt><b>xlabel</b></dt> 
<dd>default label for horizontal axe, often you want seconds or minutes, depending on xfactor. <p>Please note you can also set some defaults for ylabel, but this seems not to be a good idea in practise.</p> </dd> 
<dt><b>xfactor</b></dt> 
<dd>tsung logs statistics in its logfile every 10 seconds. By default, charts will not scale this and have seconds as horizontal axis units. By setting an xfactor of 60, you have a minute precision on horizontal axis.</dd> 
<dt><b>yfactor</b></dt> 
<dd>same as xfactor, but for vertical axis. <p>Depending on the data you obtain with your tests, you may want to adapt the vertical scale of your plotting. For example, the <b>page.mean</b> statistic is logged in milliseconds by <b>tsung</b>. You may want to display seconds if this unit better fits your measures. Then simply set <b>yfactor =</b> <b>1000</b>.</p> </dd> 
<dt><b>styles</b></dt> 
<dd>set here any number of <b>matplotlib</b> styles you want to use, separated by spaces, as available here: http://matplotlib.sourceforge.net/matplotlib.pylab.html#-plot. <p>For example, set <b>styles = b- g+ r- cx</b> for plotting first dataset (see <b>stats</b> below) with a blue solid line, second with green plus symbols, third with a red line and last with cyan cross symbols.</p> <p>This could fit a <b>stats = 200.count</b> <b>400.count</b> stats setting when plotting two <b>tsung</b> logs.</p> </dd>
</dl>
<p>You then can define any number of plot, one by section, and give them an arbitrary name. The name must be unique, and will be used for naming output images.</p>
<p>Any option available in DEFAULT section is also available in any specific chart section, with the same meaning and effect. The specific setting will systematically override the DEFAULT one.</p>
<dl> 
<dt><b>title</b></dt> 
<dd>Title of the chart, as printed into the resulting image.</dd> 
<dt><b>stats</b></dt> 
<dd>The statistics properties to use for this plotting, as named in the <i>tsung/stats</i> configuration file. Please see this bundled file for a list of what is available. <p>Tsung provide several types of statistics, as documented here: http://tsung.erlang-projects.org/user_manual.html#htoc53. The two main types of statistics used are <b>sample</b> and <b>counter</b>. A third one is <b>gauge</b> but is only use for a single statistic (users).</p> <p>sample provides count, mean, stdvar, max, min and gmean (global mean) properties, and counter provides only count and totalcount. gauge provide count and max.</p> <p>The stats setting can accept several <b>stat.property</b> elements, separated by spaces.</p> <p>Examples: <b>stats = users.count</b> to plot the number of simultaneously connected users, and <b>stats = 200.count 400.count</b> to plot given HTTP return codes count, both on the same chart.</p> <p>Please notice <b>tsplot</b> is currently limited to use only one horizontal and only one vertical scales. <b>matplotlib</b> is able to define some more complex drawings, but <b>tsplot</b> is not yet able to benefit from this.</p> </dd> 
<dt><b>legend</b></dt> 
<dd>Legend prefix, which will be followed by the legend given on command line. <p>Each plot on a chart has a legend entry, you configure here the meaning of the plot (say 'concurrent users') and <b>tsplot</b> will add it the name of the data series being plotted (say 'scenario x'). You'd obtain this legend: 'concurrent users scenario x'.</p> </dd> 
<dt><b>ylabel</b></dt> 
<dd>label for vertical axe</dd>
</dl> <h2>CONFIGURATION EXAMPLE</h2>
<p>Please see the given configuration examples which should be distributed in <i>/usr/share/doc/tsung/tsung-plotter/http.plots.en.conf</i> and <i>/usr/share/doc/tsung/tsung-plotter/pgsql.plots.en.conf</i>.</p> <h2>BUGS</h2>
<p>Please reports bugs to the mailing list &lt;tsung-users@process-one.net&gt; or in the bug tracker &lt;URL:https://support.process-one.net/browse/TSUN&gt;, see also &lt;URL:https://lists.process-one.net/mailman/listinfo/tsung-users&gt; for archives.</p> <h2>AUTHORS</h2>
<p><b>tsplot</b> is written by Dimitri Fontaine &lt;dim@tapoueh.org&gt;.</p>
