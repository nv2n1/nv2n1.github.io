---
title: "RRDs(3)"
name: "rrds"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rrds/"
description: "RRDs – Access RRDtool as a shared module"
---

<p>RRDs – Access RRDtool as a shared module</p> <h2>SYNOPSIS</h2>
<pre><code>  use RRDs;
  RRDs::error
  RRDs::last ...
  RRDs::info ...
  RRDs::create ...
  RRDs::update ...
  RRDs::updatev ...
  RRDs::graph ...
  RRDs::fetch ...
  RRDs::tune ...
  RRDs::times(start, end)
  RRDs::dump ...
  RRDs::restore ...
  RRDs::flushcached ...
  RRDs::register_fetch_cb ...
  $RRDs::VERSION</code></pre><h2>DESCRIPTION</h2> <h3>Calling Sequence</h3>
<p>This module accesses RRDtool functionality directly from within Perl. The arguments to the functions listed in the SYNOPSIS are explained in the regular RRDtool documentation. The command line call</p>

<pre> rrdtool update mydemo.rrd --template in:out N:12:13
</pre>
<p>gets turned into</p>

<pre> RRDs::update (&quot;mydemo.rrd&quot;, &quot;--template&quot;, &quot;in:out&quot;, &quot;N:12:13&quot;);
</pre>
<p>Note that</p>

<pre> --template=in:out
</pre>
<p>is also valid.</p>
<p>The RRDs::times function takes two parameters: a &quot;start&quot; and &quot;end&quot; time. These should be specified in the <b>AT-STYLE TIME SPECIFICATION</b> format used by RRDtool. See the <b>rrdfetch</b> documentation for a detailed explanation on how to specify time.</p> <h3>Error Handling</h3>
<p>The RRD functions will not abort your program even when they cannot make sense out of the arguments you fed them.</p>
<p>The function RRDs::error should be called to get the error status after each function call. If RRDs::error does not return anything then the previous function has completed its task successfully.</p>

<pre> use RRDs;
 RRDs::update (&quot;mydemo.rrd&quot;,&quot;N:12:13&quot;);
 my $ERR=RRDs::error;
 die &quot;ERROR while updating mydemo.rrd: $ERR\n&quot; if $ERR;
</pre> <h3>Return Values</h3>
<p>The functions RRDs::last, RRDs::graph, RRDs::info, RRDs::fetch and RRDs::times return their findings.</p>
<p><b>RRDs::last</b> returns a single INTEGER representing the last update time.</p>

<pre> $lastupdate = RRDs::last ...
</pre>
<p><b>RRDs::graph</b> returns an ARRAY containing the x-size and y-size of the created image and a pointer to an array with the results of the PRINT arguments.</p>

<pre> ($result_arr,$xsize,$ysize) = RRDs::graph ...
 print &quot;Imagesize: ${xsize}x${ysize}\n&quot;;
 print &quot;Averages: &quot;, (join &quot;, &quot;, @$averages);
</pre>
<p><b>RRDs::info</b> returns a pointer to a hash. The keys of the hash represent the property names of the RRD and the values of the hash are the values of the properties.</p>

<pre> $hash = RRDs::info &quot;example.rrd&quot;;
 foreach my $key (keys %$hash){
   print &quot;$key = $$hash{$key}\n&quot;;
 }
</pre>
<p><b>RRDs::graphv</b> takes the same parameters as <b>RRDs::graph</b> but it returns a pointer to hash. The hash returned contains meta information about the graph. Like its size as well as the position of the graph area on the image. When calling with '-' as the filename then the contents of the graph will be returned in the hash as well (key 'image').</p>
<p><b>RRDs::updatev</b> also returns a pointer to hash. The keys of the hash are concatenated strings of a timestamp, RRA index, and data source name for each consolidated data point (CDP) written to disk as a result of the current update call. The hash values are CDP values.</p>
<p><b>RRDs::fetch</b> is the most complex of the pack regarding return values. There are 4 values. Two normal integers, a pointer to an array and a pointer to an array of pointers.</p>

<pre>  my ($start,$step,$names,$data) = RRDs::fetch ... 
  print &quot;Start:       &quot;, scalar localtime($start), &quot; ($start)\n&quot;;
  print &quot;Step size:   $step seconds\n&quot;;
  print &quot;DS names:    &quot;, join (&quot;, &quot;, @$names).&quot;\n&quot;;
  print &quot;Data points: &quot;, $#$data + 1, &quot;\n&quot;;
  print &quot;Data:\n&quot;;
  for my $line (@$data) {
    print &quot;  &quot;, scalar localtime($start), &quot; ($start) &quot;;
    $start += $step;
    for my $val (@$line) {
      printf &quot;%12.1f &quot;, $val;
    }
    print &quot;\n&quot;;
  }
</pre>
<p><b>RRDs::xport</b> exposes the rrdxport functionality and returns data with the following structure:</p>

<pre>  my ($start,$end,$step,$cols,$names,$data) = RRDs::xport ...
  
  # $start : timestamp
  # $end   : timestamp
  # $step  : seconds
  # $cols  : number of returned columns
  # $names : arrayref with the names of the columns
  # $data  : arrayref of arrayrefs with the data (first index is time, second is column)
</pre>
<p><b>RRDs::times</b> returns two integers which are the number of seconds since epoch (1970-01-01) for the supplied &quot;start&quot; and &quot;end&quot; arguments, respectively.</p>
<p>See the examples directory for more ways to use this extension.</p> <h3>Fetch Callback Function</h3>
<p>Normally when using graph, xport or fetch the data you see will come from an actual rrd file. Some people who like the look of rrd charts, therefore export their data from a database and then load it into an rrd file just to be able to call rrdgraph on it. Using a custom callback, you can supply your own code for handling the data requests from graph, xport and fetch.</p>
<p>To do this, you have to first write a fetch function in perl, and then register this function using &quot;RRDs::fetch_register_callback&quot;.</p>
<p>Finally you can use the pseudo path name <b>cb//</b>[<i>filename</i>] to tell rrdtool to use your callback routine instead of the normal rrdtool fetch function to organize the data required.</p>
<p>The callback function must look like this:</p>

<pre>  sub fetch_callback {
      my $args_hash = shift;
      # {
      #  filename =&gt; 'cb//somefilename',
      #  cd =&gt; 'AVERAGE',
      #  start =&gt; 1401295291,   
      #  end =&gt; 1401295591,
      #  step =&gt; 300 }
      # do some clever thing to get that data ready    
      return {
          start =&gt; $unix_timestamp,
          step =&gt; $step_width,
          data =&gt; {
              dsName1 =&gt; [ value1, value2, ... ],
              dsName2 =&gt; [ value1, value2, ... ],
              dsName3 =&gt; [ value1, value2, ... ],
          }
     };
  }
</pre> <h2>NOTE</h2>
<p>If you are manipulating the TZ variable you should also call the POSIX function <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) to initialize all internal states of the library for properly operating in the timezone of your choice.</p>

<pre> use POSIX qw(tzset);
 $ENV{TZ} = 'CET';   
 POSIX::tzset();
</pre> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
