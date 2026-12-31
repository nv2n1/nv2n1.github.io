---

title: "rrdupdate(1)"
name: "rrdupdate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdupdate/"
description: "rrdupdate – Store a new set of values into the RRD"
---

<p>rrdupdate – Store a new set of values into the RRD</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool {update | updatev} filename [--template|-t ds-name[:ds-name]...] [--skip-past-updates|-s] [--daemon|-d address] [--] N:value[:value]... timestamp:value[:value]... at-timestamp@value[:value]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>update</b> function feeds new data values into an <b>RRD</b>. The data is time aligned (interpolated) according to the properties of the <b>RRD</b> to which the data is written.</p>
<dl> 
<dt><b>updatev</b></dt> 
<dd>This alternate version of <b>update</b> takes the same arguments and performs the same function. The <i>v</i> stands for <i>verbose</i>, which describes the output returned. <b>updatev</b> returns a list of any and all consolidated data points (CDPs) written to disk as a result of the invocation of update. The values are indexed by timestamp (time_t), RRA (consolidation function and PDPs per CDP), and data source (name). Note that depending on the arguments of the current and previous call to update, the list may have no entries or a large number of entries. <p>Since <b>updatev</b> requires direct disk access, the <b>--daemon</b> option cannot be used with this command.</p> </dd> 
<dt><i>filename</i></dt> 
<dd>The name of the <b>RRD</b> you want to update.</dd> 
<dt><b>--locking</b>|<b>-L</b> <b>try</b>|<b>block</b>|<b>none</b></dt> 
<dd>Lock the <b>RRD</b> file in the given mode: <b>try</b> fails, when the file is locked by another process, <b>block</b> waits until the lock is released and <b>none</b> skips locking at all. The default is read from the <b>$RRD_LOCKING</b><b></b> environment variable and falls back to <b>try</b> when such a variable does not exist.</dd> 
<dt><b>--template</b>|<b>-t</b> <i>ds-name</i>[<b>:</b><i>ds-name</i>]...</dt> 
<dd>By default, the <b>update</b> function expects its data input in the order the data sources are defined in the RRD, excluding any COMPUTE data sources (i.e. if the third data source <b>DST</b> is COMPUTE, the third input value will be mapped to the fourth data source in the <b>RRD</b> and so on). This is not very error resistant, as you might be sending the wrong data into an RRD. <p>The template switch allows you to specify which data sources you are going to update and in which order. If the data sources specified in the template are not available in the RRD file, the update process will abort with an error message.</p> <p>While it appears possible with the template switch to update data sources asynchronously, <b>RRDtool</b> implicitly assigns non-COMPUTE data sources missing from the template the <i>*UNKNOWN*</i> value.</p> <p>Do not specify a value for a COMPUTE <b>DST</b> in the <b>update</b> function. If this is done accidentally (and this can only be done using the template switch), <b>RRDtool</b> will ignore the value specified for the COMPUTE <b>DST</b>.</p> <p>The caching daemon rrdcached cannot be used together with templates yet.</p> </dd> 
<dt><b>--skip-past-updates</b>|<b>-s</b></dt> 
<dd>When updating an rrd file with data earlier than the latest update already applied, rrdtool will issue an error message and abort. This option instructs rrdtool to silently skip such data. It can be useful when re-playing old data into an rrd file and you are not sure how many updates have already been applied.</dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>If given, <b>RRDtool</b> will try to connect to the caching daemon rrdcached at <i>address</i>. If the connection is successfully established the values will be sent to the daemon instead of accessing the files directly. If the connection cannot be established it will fall back to direct file-access. While this is convenient, it can silently create problems so please read the warning in the examples. <p>For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.</p> </dd> 
<dt>{<b>N</b> | <i>timestamp</i>}<b>:</b><i>value</i>[<b>:</b><i>value</i>]...</dt> 
<dd>The data used for updating the RRD was acquired at a certain time. This time can either be defined in seconds since 1970-01-01 or by using the letter 'N', in which case the update time is set to be the current time. Negative time values are subtracted from the current time. An AT_STYLE TIME SPECIFICATION (see the <i>rrdfetch</i> documentation) may also be used by delimiting the end of the time specification with the '@' character instead of a ':'. Getting the timing right to the second is especially important when you are working with data-sources of type <b>COUNTER</b>, <b>DERIVE</b>, <b>DCOUNTER</b>, <b>DDERIVE</b> or <b>ABSOLUTE</b>. <p>When using negative time values, options and data have to be separated by two dashes (<b>--</b>), else the time value would be parsed as an option. See below for an example.</p> <p>The remaining elements of the argument are DS updates. The order of this list is the same as the order the data sources were defined in the RRA. If there is no data for a certain data-source, the letter <b>U</b> (e.g., N:0.1:U:1) can be specified.</p> <p>The format of the value acquired from the data source is dependent on the data source type chosen. Normally it will be numeric, but the data acquisition modules may impose their very own parsing of this parameter as long as the colon (<b>:</b>) remains the data source value separator.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used to change the behavior of &quot;rrdtool update&quot;:</p>
<dl> 
<dt><b>RRDCACHED_ADDRESS</b></dt> 
<dd>If this environment variable is set it will have the same effect as specifying the &quot;--daemon&quot; option on the command line. If both are present, the command line argument takes precedence.</dd> 
<dt><b>RRDCACHED_STRIPPATH</b></dt> 
<dd>If this environment variable is set it will strip the leading string from the filename prior to sending the filename to rrdcached. This is mostly intended to allow rrdcached to work with xymon and cacti tools without having to modify those tools.</dd> 
<dt><b>RRD_LOCKING</b></dt> 
<dd>If this environment variable is set, the <b>RRD</b> file is locked in the given mode: <b>try</b> fails, when the file is locked by another process, <b>block</b> waits until the lock is released and <b>none</b> skips locking at all. <p>This variable can be overridden by the <b>--locking</b> command line option.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<ul> <li>&quot;rrdtool update demo1.rrd N:3.44:3.15:U:23&quot; <p>Update the database file demo1.rrd with 3 known and one <i>*UNKNOWN*</i> value. Use the current time as the update time.</p> </li> <li>&quot;rrdtool update demo2.rrd 887457267:U 887457521:22 887457903:2.7&quot; <p>Update the database file demo2.rrd which expects data from a single data-source, three times. First with an <i>*UNKNOWN*</i> value then with two regular readings. The update interval seems to be around 300 seconds.</p> </li> <li>&quot;rrdtool update demo3.rrd -- -5:21 N:42&quot; <p>Update the database file demo3.rrd two times, using five seconds in the past and the current time as the update times.</p> </li> <li>&quot;rrdtool update --daemon unix:/tmp/rrdd.sock demo4.rrd N:23&quot; <p>Use the UNIX domain socket &quot;/tmp/rrdd.sock&quot; to contact the caching daemon. If the caching daemon is not available, update the file &quot;demo4.rrd&quot; directly. <b>WARNING:</b> Since a relative path is specified, the following disturbing effect may occur: If the daemon is available, the file relative to the working directory <b>of the daemon</b> is used. If the daemon is not available, the file relative to the current working directory of the invoking process is used. <b>This may update two different files depending on whether the daemon could be</b> <b>reached or not.</b> Don't do relative paths, kids!</p> </li>
</ul> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;, Florian Forster &lt;octo at verplant.org&gt;</p>
