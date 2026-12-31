---

title: "rrdxport(1)"
name: "rrdxport"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdxport/"
description: "rrdxport – Export data in XML format based on data from one or several RRD"
---

<p>rrdxport – Export data in XML format based on data from one or several RRD</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool xport [-s|--start seconds] [-e|--end seconds] [-m|--maxrows rows] [--step value] [--json] [-t|--showtime] [--enumds] [--daemon|-d address] [DEF:vname=rrd:ds-name:CF] [CDEF:vname=rpn-expression] [XPORT:vname[:legend]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xport</b> function's main purpose is to write an XML formatted representation of the data stored in one or several <b>RRD</b>s. It can also extract numerical reports.</p>
<p>If no <i>XPORT</i> statements are found, there will be no output.</p>
<dl> 
<dt><b>-s</b>|<b>--start</b> <i>seconds</i> (default end-1day)</dt> 
<dd>The time when the exported range should begin. Time in seconds since epoch (1970-01-01) is required. Negative numbers are relative to the current time. By default one day worth of data will be printed. See also &quot;AT-STYLE TIME SPECIFICATION&quot; in rrdfetch for a detailed explanation on how to specify time. <p>See &quot;OUTPUT FORMAT&quot; below for details on how this affects the output.</p> </dd> 
<dt><b>-e</b>|<b>--end</b> <i>seconds</i> (default now)</dt> 
<dd>The time when the exported range should end. Time in seconds since epoch. See also &quot;AT-STYLE TIME SPECIFICATION&quot; in rrdfetch for a detailed explanation on how to specify time. <p>See &quot;OUTPUT FORMAT&quot; below for details on how this affects the output.</p> </dd> 
<dt><b>-m</b>|<b>--maxrows</b> <i>rows</i> (default 400 rows)</dt> 
<dd>This works like the <b>-w</b>|<b>--width</b> parameter of <i>rrdgraph</i>. In fact it is exactly the same, but the parameter was renamed to describe its purpose in this module. See <i>rrdgraph</i> documentation for details.</dd> 
<dt><b>--step</b> <i>value</i> (default automatic)</dt> 
<dd>See rrdgraph documentation.</dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>Address of the rrdcached daemon. If specified, a &quot;flush&quot; command is sent to the server before reading the RRD files. This allows <b>rrdtool</b> to return fresh data even if the daemon is configured to cache values for a long time. For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.  <pre>  rrdtool xport --daemon unix:/var/run/rrdcached.sock ...
    </pre> </dd> 
<dt><b>-t</b>|<b>--showtime</b></dt> 
<dd>include the time into each data row.</dd> 
<dt><b>--json</b></dt> 
<dd>produce json formatted output (instead of xml)</dd> 
<dt><b>--enumds</b></dt> 
<dd>The generated xml should contain the data values in enumerated tags.  <pre> &lt;v0&gt;val&lt;/v0&gt;&lt;v1&gt;val&lt;/v1&gt;
    </pre> </dd> 
<dt><b>DEF:</b><i>vname</i><b>=</b><i>rrd</i><b>:</b><i>ds-name</i><b>:</b><i>CF</i></dt> 
<dd>See <i>rrdgraph</i> documentation.</dd> 
<dt><b>CDEF:</b><i>vname</i><b>=</b><i>rpn-expression</i></dt> 
<dd>See <i>rrdgraph</i> documentation.</dd> 
<dt><b>XPORT:</b><i>vname</i>[<b>:</b><i>legend</i>]</dt> 
<dd>At least one <i>XPORT</i> statement should be present. The values referenced by <i>vname</i> are printed. Optionally add a legend.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>The output is enclosed in an <b>xport</b> element and contains two blocks. The first block is enclosed by a <b>meta</b> element and contains some meta data. The second block is enclosed by a <b>data</b> element and contains the data rows.</p>
<p>Let's assume that the <i>xport</i> command looks like this:</p>

<pre>  rrdtool xport \
          --start now-1h --end now \
          DEF:xx=host-inout.lo.rrd:output:AVERAGE \
          DEF:yy=host-inout.lo.rrd:input:AVERAGE \
          CDEF:aa=xx,yy,+,8,* \
          XPORT:xx:&quot;out bytes&quot; \
          XPORT:aa:&quot;in and out bits&quot;
</pre>
<p>The resulting meta data section is (the values will depend on the RRD characteristics):</p>

<pre>  &lt;meta&gt;
    &lt;start&gt;1020611700&lt;/start&gt;
    &lt;step&gt;300&lt;/step&gt;
    &lt;end&gt;1020615600&lt;/end&gt;
    &lt;rows&gt;14&lt;/rows&gt;
    &lt;columns&gt;2&lt;/columns&gt;
    &lt;legend&gt;
      &lt;entry&gt;out bytes&lt;/entry&gt;
      &lt;entry&gt;in and out bits&lt;/entry&gt;
    &lt;/legend&gt;
  &lt;/meta&gt;
</pre>
<p>The resulting data section is:</p>

<pre>  &lt;data&gt;
    &lt;row&gt;&lt;t&gt;1020611700&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020612000&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020612300&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020612600&lt;/t&gt;&lt;v&gt;3.4113333333e+00&lt;/v&gt;&lt;v&gt;5.4581333333e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020612900&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020613200&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020613500&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020613800&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020614100&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020614400&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020614700&lt;/t&gt;&lt;v&gt;3.7333333333e+00&lt;/v&gt;&lt;v&gt;5.9733333333e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020615000&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020615300&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
    &lt;row&gt;&lt;t&gt;1020615600&lt;/t&gt;&lt;v&gt;NaN&lt;/v&gt;&lt;v&gt;NaN&lt;/v&gt;&lt;/row&gt;
  &lt;/data&gt;
</pre>
<p>All the statistics in the output will use the same step. The first sample will be the first sample starting immediately after <b>--start</b>. The last sample will be the one ending at or immediately after <b>--end</b>.</p>
<p>Each sample has a timestamp and one or more values. The timestamps associated with a value in RRDtool ALWAYS represent the time the sample was taken. Since any value you sample will represent some sort of past state your sampling apparatus has gathered, the timestamp will always be at the end of the sampling period.</p>
<p>RRDtool does not store the actual samples, but does internal resampling of the values presented to it. Nevertheless when a data value is presented with a single timestamp the timestamp is at the end of the period the value represents. Note that the timestamp itself is outside the period the sample is valid for. For more details about this, see PDP calculation explanation.</p>
<p>So the time range for a sample with a timestamp is actually from &quot;timestamp - step&quot; inclusive to &quot;timestamp&quot; exclusive.</p>
<p>The first line of the sample output:</p>

<pre>    &lt;row&gt;&lt;t&gt;1020611700&lt;/t&gt;&lt;v&gt;3.4000000000e+00&lt;/v&gt;&lt;v&gt;5.4400000000e+01&lt;/v&gt;&lt;/row&gt;
</pre>
<p>therefore means that the values for the interval 1020611400 to 1020611699 were 3.4 and 54.4 for &quot;out bytes&quot; and &quot;in and out bits&quot; respectively, because the value was taken at 1020611700.</p> <h2>EXAMPLE 1</h2>
<pre>  rrdtool xport \
          DEF:out=if1-inouts.rrd:outoctets:AVERAGE \
          XPORT:out:&quot;out bytes&quot;
</pre> <h2>EXAMPLE 2</h2>
<pre>  rrdtool xport \
          DEF:out1=if1-inouts.rrd:outoctets:AVERAGE \
          DEF:out2=if2-inouts.rrd:outoctets:AVERAGE \
          CDEF:sum=out1,out2,+ \
          XPORT:out1:&quot;if1 out bytes&quot; \
          XPORT:out2:&quot;if2 out bytes&quot; \
          XPORT:sum:&quot;output sum&quot;
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used to change the behavior of &quot;rrdtool xport&quot;:</p>
<dl> 
<dt><b>RRDCACHED_ADDRESS</b></dt> 
<dd>If this environment variable is set it will have the same effect as specifying the &quot;--daemon&quot; option on the command line. If both are present, the command line argument takes precedence.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
