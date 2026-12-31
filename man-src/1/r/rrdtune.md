---

title: "rrdtune(1)"
name: "rrdtune"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdtune/"
description: "rrdtune – Modify some basic properties of a Round Robin Database"
---

<p>rrdtune – Modify some basic properties of a Round Robin Database</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool tune filename [--heartbeat|-h ds-name:heartbeat] [--minimum|-i ds-name:min] [--maximum|-a ds-name:max] [--data-source-type|-d ds-name:DST] [--data-source-rename|-r old-name:new-name] [--deltapos|-p scale-value] [--deltaneg|-n scale-value] [--failure-threshold|-f failure-threshold] [--window-length|-w window-length] [--alpha|-x adaption-parameter] [--beta|-y adaption-parameter] [--gamma|-z adaption-parameter] [--gamma-deviation|-v adaption-parameter] [--smoothing-window|-s fraction-of-season] [--smoothing-window-deviation|-S fraction-of-season] [--aberrant-reset|-b ds-name] [--step|-t newstep] [--daemon|-D address] [DEL:ds-name] [DS:ds-spec] [DELRRA:index] [RRA:rra-spec] [RRA#index:[+-=]&lt;number]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The tune option allows you to alter some of the basic configuration values stored in the header area of a Round Robin Database (<b>RRD</b>).</p>
<p>One application of the <b>tune</b> function is to relax the validation rules on an <b>RRD</b>. This allows you to fill a new <b>RRD</b> with data available in larger intervals than what you would normally want to permit. Be very careful with tune operations for COMPUTE data sources. Setting the <i>min</i>, <i>max</i>, and <i>heartbeat</i> for a COMPUTE data source without changing the data source type to a non-COMPUTE <b>DST</b> WILL corrupt the data source header in the <b>RRD</b>.</p>
<p>A second application of the <b>tune</b> function is to set or alter parameters used by the specialized function <b>RRAs</b> for aberrant behavior detection.</p>
<p>Still another application is to add or remove data sources (DS) or add / remove or alter some aspects of round-robin archives (RRA). These operations are not really done in-place, but rather generate a new RRD file internally and move it over the original file. Data is kept intact during these operations. For even more in-depth modifications you may review the <b>--source</b> and <b>--template</b> options of the <b>create</b> function which allow you to combine multiple RRD files into a new one and which is even more clever in what data it is able to keep or &quot;regenerate&quot;.</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>The name of the <b>RRD</b> you want to tune.</dd> 
<dt><b>--heartbeat</b>|<b>-h</b> <i>ds-name</i>:<i>heartbeat</i></dt> 
<dd>modify the <i>heartbeat</i> of a data source. By setting this to a high value the RRD will accept things like one value per day.</dd> 
<dt><b>--minimum</b>|<b>-i</b> <i>ds-name</i>:<i>min</i></dt> 
<dd>alter the minimum value acceptable as input from the data source. Setting <i>min</i> to 'U' will disable this limit.</dd> 
<dt><b>--maximum</b>|<b>-a</b> <i>ds-name</i>:<i>max</i></dt> 
<dd>alter the maximum value acceptable as input from the data source. Setting <i>max</i> to 'U' will disable this limit.</dd> 
<dt><b>--data-source-type</b>|<b>-d</b> <i>ds-name</i>:<i>DST</i></dt> 
<dd>alter the type <b>DST</b> of a data source.</dd> 
<dt><b>--data-source-rename</b>|<b>-r</b> <i>old-name</i>:<i>new-name</i></dt> 
<dd>rename a data source.</dd> 
<dt><b>--deltapos</b>|<b>-p</b> <i>scale-value</i></dt> 
<dd>Alter the deviation scaling factor for the upper bound of the confidence band used internally to calculate violations for the FAILURES <b>RRA</b>. The default value is 2. Note that this parameter is not related to graphing confidence bounds which must be specified as a CDEF argument to generate a graph with confidence bounds. The graph scale factor need not to agree with the value used internally by the FAILURES <b>RRA</b>.</dd> 
<dt><b>--deltaneg</b>|<b>-n</b> <i>scale-value</i></dt> 
<dd>Alter the deviation scaling factor for the lower bound of the confidence band used internally to calculate violations for the FAILURES <b>RRA</b>. The default value is 2. As with <b>--deltapos</b>, this argument is unrelated to the scale factor chosen when graphing confidence bounds.</dd> 
<dt><b>--failure-threshold</b>|<b>-f</b> <i>failure-threshold</i></dt> 
<dd>Alter the number of confidence bound violations that constitute a failure for purposes of the FAILURES <b>RRA</b>. This must be an integer less than or equal to the window length of the FAILURES <b>RRA</b>. This restriction is not verified by the tune option, so one can reset failure-threshold and window-length simultaneously. Setting this option will reset the count of violations to 0.</dd> 
<dt><b>--window-length</b>|<b>-w</b> <i>window-length</i></dt> 
<dd>Alter the number of time points in the temporal window for determining failures. This must be an integer greater than or equal to the window length of the FAILURES <b>RRA</b> and less than or equal to 28. Setting this option will reset the count of violations to 0.</dd> 
<dt><b>--alpha</b>|<b>-x</b> <i>adaption-parameter</i></dt> 
<dd>Alter the intercept adaptation parameter for the Holt-Winters forecasting algorithm. This parameter must be between 0 and 1.</dd> 
<dt><b>--beta</b>|<b>-y</b> <i>adaption-parameter</i></dt> 
<dd>Alter the slope adaptation parameter for the Holt-Winters forecasting algorithm. This parameter must be between 0 and 1.</dd> 
<dt><b>--gamma</b>|<b>-z</b> <i>adaption-parameter</i></dt> 
<dd>Alter the seasonal coefficient adaptation parameter for the SEASONAL <b>RRA</b>. This parameter must be between 0 and 1.</dd> 
<dt><b>--gamma-deviation</b>|<b>-v</b> <i>adaption-parameter</i></dt> 
<dd>Alter the seasonal deviation adaptation parameter for the DEVSEASONAL <b>RRA</b>. This parameter must be between 0 and 1.</dd> 
<dt><b>--smoothing-window</b>|<b>-s</b> <i>fraction-of-season</i></dt> 
<dd>Alter the size of the smoothing window for the SEASONAL <b>RRA</b>. This must be between 0 and 1.</dd> 
<dt><b>--smoothing-window-deviation</b>|<b>-S</b> <i>fraction-of-season</i></dt> 
<dd>Alter the size of the smoothing window for the DEVSEASONAL <b>RRA</b>. This must be between 0 and 1.</dd> 
<dt><b>--aberrant-reset</b>|<b>-b</b> <i>ds-name</i></dt> 
<dd>This option causes the aberrant behavior detection algorithm to reset for the specified data source; that is, forget all it is has learnt so far. Specifically, for the HWPREDICT or MHWPREDICT <b>RRA</b>, it sets the intercept and slope coefficients to unknown. For the SEASONAL <b>RRA</b>, it sets all seasonal coefficients to unknown. For the DEVSEASONAL <b>RRA</b>, it sets all seasonal deviation coefficients to unknown. For the FAILURES <b>RRA</b>, it erases the violation history. Note that reset does not erase past predictions (the values of the HWPREDICT or MHWPREDICT <b>RRA</b>), predicted deviations (the values of the DEVPREDICT <b>RRA</b>), or failure history (the values of the FAILURES <b>RRA</b>). This option will function even if not all the listed <b>RRAs</b> are present. <p>Due to the implementation of this option, there is an indirect impact on other data sources in the RRD. A smoothing algorithm is applied to SEASONAL and DEVSEASONAL values on a periodic basis. During bootstrap initialization this smoothing is deferred. For efficiency, the implementation of smoothing is not data source specific. This means that utilizing reset for one data source will delay running the smoothing algorithm for all data sources in the file. This is unlikely to have serious consequences, unless the data being collected for the non-reset data sources is unusually volatile during the reinitialization period of the reset data source.</p> <p>Use of this tuning option is advised when the behavior of the data source time series changes in a drastic and permanent manner.</p> </dd> 
<dt><b>--step</b>|<b>-t</b> <i>newstep</i></dt> 
<dd>Changes the step size of the RRD to newstep. <p>TODO: add proper documentation</p> </dd> 
<dt><b>--daemon</b>|<b>-D</b> <i>address</i></dt> 
<dd><b>NOTE</b>: Because the <b>-d</b> (small letter 'd') option was already taken, this function (unlike most other) uses the capital letter 'D' for the one-letter option to name the cache daemon. <p>If given, <b>RRDtool</b> will try to connect to the caching daemon rrdcached at <i>address</i> and will fail if the connection cannot be established. If the connection is successfully established the data for the <i>filename</i> will be flushed before performing the copy/modify operation. Afterwards the <i>filename</i> will be forgotten by the cache daemon, so that the next access using the caching daemon will read the proper structure.</p> <p>This sequence of operations is designed to achieve a consistent overall result with respect to RRD internal file consistency when using one of the <b>DS</b> or <b>RRA</b> changing operations (that is: the resulting file should always be a valid RRD file, regardless of concurrent updates through the caching daemon). Regarding data consistency such guarantees are not made: Without external synchronization concurrent updates may be lost.</p> <p>For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.</p> </dd> 
<dt><b>DEL:</b><i>ds-name</i></dt> 
<dd>Every data source named with a DEL specification will be removed. The resulting RRD will miss both the definition and the data for that data source. Multiple DEL specifications are permitted.</dd> 
<dt><b>DS:</b><i>ds-spec</i></dt> 
<dd>For every such data source definition (for the exact syntax see the <b>create</b> command), a new data source will be added to the RRD. Multiple DS specifications are permitted.</dd> 
<dt><b>DELRRA:</b><i>index</i></dt> 
<dd>Removes the RRA with index <i>index</i>. The index is zero-based, that is the very first RRA has index 0.</dd> 
<dt><b>RRA:</b><i>rra-spec</i></dt> 
<dd>For every such archive definition (for the exact syntax see the <b>create</b> command), a new RRA will be added to the output RRD. Multiple RRA specifications are permitted.</dd> 
<dt><b>RRA#</b><i>index</i>:[+-=]&lt;number&gt;</dt> 
<dd>Adds/removes or sets the given number of rows for the RRA with index &lt;index&gt;. The index is zero-based, that is the very first RRA has index 0.</dd>
</dl> <h2>EXAMPLE 1</h2>
<p>&quot;rrdtool tune data.rrd -h in:100000 -h out:100000 -h through:100000&quot;</p>
<p>Set the minimum required heartbeat for data sources 'in', 'out' and 'through' to 100'000 seconds which is a little over one day in data.rrd. This would allow to feed old data from MRTG-2.0 right into RRDtool without generating *UNKNOWN* entries.</p> <h2>EXAMPLE 2</h2>
<p>&quot;rrdtool tune monitor.rrd --window-length 5 --failure-threshold 3&quot;</p>
<p>If the FAILURES <b>RRA</b> is implicitly created, the default window-length is 9 and the default failure-threshold is 7. This command now defines a failure as 3 or more violations in a temporal window of 5 time points.</p> <h2>EXAMPLE 3</h2>
<p>&quot;rrdtool tune some.rrd DEL:a RRA#0:+10&quot;</p>
<p>Delete the data source named <b>a</b> and extend the very first archive by 10 rows. This will in fact replace the input RRD with a new RRD keeping all existing data. For most practical use cases this is identical to a real in-place modification.</p> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;, Peter Stamfest &lt;peter@stamfest.at&gt;</p>
