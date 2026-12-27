---
title: "DBI::Profile(3)"
name: "dbi-profile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-profile/"
description: "DBI::Profile – Performance profiling and benchmarking for the DBI"
---

<p>DBI::Profile – Performance profiling and benchmarking for the DBI</p> <h2>SYNOPSIS</h2>
<p>The easiest way to enable DBI profiling is to set the DBI_PROFILE environment variable to 2 and then run your code as usual:</p><pre><code>  DBI_PROFILE=2 prog.pl</code></pre><p>This will profile your program and then output a textual summary grouped by query when the program exits. You can also enable profiling by setting the Profile attribute of any DBI handle:</p><pre><code>  $dbh-&gt;{Profile} = 2;</code></pre><p>Then the summary will be printed when the handle is destroyed.</p><p>Many other values apart from are possible - see "ENABLING A PROFILE" below.</p><h2>DESCRIPTION</h2>
<p>The DBI::Profile module provides a simple interface to collect and report performance and benchmarking data from the DBI.</p>
<p>For a more elaborate interface, suitable for larger programs, see DBI::ProfileDumper and dbiprof. For Apache/mod_perl applications see DBI::ProfileDumper::Apache.</p> <h2>OVERVIEW</h2>
<p>Performance data collection for the DBI is built around several concepts which are important to understand clearly.</p>
<dl> 
<dt>Method Dispatch</dt> 
<dd>Every method call on a DBI handle passes through a single 'dispatch' function which manages all the common aspects of DBI method calls, such as handling the RaiseError attribute.</dd> 
<dt>Data Collection</dt> 
<dd>If profiling is enabled for a handle then the dispatch code takes a high-resolution timestamp soon after it is entered. Then, after calling the appropriate method and just before returning, it takes another high-resolution timestamp and calls a function to record the information. That function is passed the two timestamps plus the DBI handle and the name of the method that was called. That data about a single DBI method call is called a <i>profile sample</i>.</dd> 
<dt>Data Filtering</dt> 
<dd>If the method call was invoked by the DBI or by a driver then the call is ignored for profiling because the time spent will be accounted for by the original 'outermost' call for your code. <p>For example, the calls that the <b>selectrow_arrayref()</b> method makes to <b>prepare()</b> and <b>execute()</b> etc. are not counted individually because the time spent in those methods is going to be allocated to the <b>selectrow_arrayref()</b> method when it returns. If this was not done then it would be very easy to double count time spent inside the DBI.</p> </dd> 
<dt>Data Storage Tree</dt> 
<dd>The profile data is accumulated as 'leaves on a tree'. The 'path' through the branches of the tree to a particular leaf is determined dynamically for each sample. This is a key feature of DBI profiling. <p>For each profiled method call the DBI walks along the Path and uses each value in the Path to step into and grow the Data tree.</p> <p>For example, if the Path is</p>  <pre>  [ 'foo', 'bar', 'baz' ]
    </pre> <p>then the new profile sample data will be <i>merged</i> into the tree at</p>  <pre>  $h-&gt;{Profile}-&gt;{Data}-&gt;{foo}-&gt;{bar}-&gt;{baz}
    </pre> <p>But it's not very useful to merge all the call data into one leaf node (except to get an overall 'time spent inside the DBI' total). It's more common to want the Path to include dynamic values such as the current statement text and/or the name of the method called to show what the time spent inside the DBI was for.</p> <p>The Path can contain some 'magic cookie' values that are automatically replaced by corresponding dynamic values when they're used. These magic cookies always start with a punctuation character.</p> <p>For example a value of '&quot;!MethodName&quot;' in the Path causes the corresponding entry in the Data to be the name of the method that was called. For example, if the Path was:</p>  <pre>  [ 'foo', '!MethodName', 'bar' ]
    </pre> <p>and the <b>selectall_arrayref()</b> method was called, then the profile sample data for that call will be merged into the tree at:</p>  <pre>  $h-&gt;{Profile}-&gt;{Data}-&gt;{foo}-&gt;{selectall_arrayref}-&gt;{bar}
    </pre> </dd> 
<dt>Profile Data</dt> 
<dd>Profile data is stored at the 'leaves' of the tree as references to an array of numeric values. For example:  <pre>  [
    106,                  # 0: count of samples at this node
    0.0312958955764771,   # 1: total duration
    0.000490069389343262, # 2: first duration
    0.000176072120666504, # 3: shortest duration
    0.00140702724456787,  # 4: longest duration
    1023115819.83019,     # 5: time of first sample
    1023115819.86576,     # 6: time of last sample
  ]
    </pre> <p>After the first sample, later samples always update elements 0, 1, and 6, and may update 3 or 4 depending on the duration of the sampled call.</p> </dd>
</dl> <h2>ENABLING A PROFILE</h2>
<p>Profiling is enabled for a handle by assigning to the Profile attribute. For example:</p>

<pre>  $h-&gt;{Profile} = DBI::Profile-&gt;new();
</pre>
<p>The Profile attribute holds a blessed reference to a hash object that contains the profile data and attributes relating to it.</p>
<p>The class the Profile object is blessed into is expected to provide at least a DESTROY method which will dump the profile data to the DBI trace file handle (STDERR by default).</p>
<p>All these examples have the same effect as each other:</p>

<pre>  $h-&gt;{Profile} = 0;
  $h-&gt;{Profile} = &quot;/DBI::Profile&quot;;
  $h-&gt;{Profile} = DBI::Profile-&gt;new();
  $h-&gt;{Profile} = {};
  $h-&gt;{Profile} = { Path =&gt; [] };
</pre>
<p>Similarly, these examples have the same effect as each other:</p>

<pre>  $h-&gt;{Profile} = 6;
  $h-&gt;{Profile} = &quot;6/DBI::Profile&quot;;
  $h-&gt;{Profile} = &quot;!Statement:!MethodName/DBI::Profile&quot;;
  $h-&gt;{Profile} = { Path =&gt; [ '!Statement', '!MethodName' ] };
</pre>
<p>If a non-blessed hash reference is given then the DBI::Profile module is automatically &quot;require&quot;'d and the reference is blessed into that class.</p>
<p>If a string is given then it is processed like this:</p>

<pre>    ($path, $module, $args) = split /\//, $string, 3
    @path = split /:/, $path
    @args = split /:/, $args
    eval &quot;require $module&quot; if $module
    $module ||= &quot;DBI::Profile&quot;
    $module-&gt;new( Path =&gt; \@Path, @args )
</pre>
<p>So the first value is used to select the Path to be used (see below). The second value, if present, is used as the name of a module which will be loaded and it's &quot;new&quot; method called. If not present it defaults to DBI::Profile. Any other values are passed as arguments to the &quot;new&quot; method. For example: &quot;&quot;2/DBIx::OtherProfile/Foo:42&quot;&quot;.</p>
<p>Numbers can be used as a shorthand way to enable common Path values. The simplest way to explain how the values are interpreted is to show the code:</p>

<pre>    push @Path, &quot;DBI&quot;           if $path_elem &amp; 0x01;
    push @Path, &quot;!Statement&quot;    if $path_elem &amp; 0x02;
    push @Path, &quot;!MethodName&quot;   if $path_elem &amp; 0x04;
    push @Path, &quot;!MethodClass&quot;  if $path_elem &amp; 0x08;
    push @Path, &quot;!Caller2&quot;      if $path_elem &amp; 0x10;
</pre>
<p>So &quot;2&quot; is the same as &quot;!Statement&quot; and &quot;6&quot; (2+4) is the same as &quot;!Statement:!Method&quot;. Those are the two most commonly used values. Using a negative number will reverse the path. Thus &quot;-6&quot; will group by method name then statement.</p>
<p>The splitting and parsing of string values assigned to the Profile attribute may seem a little odd, but there's a good reason for it. Remember that attributes can be embedded in the Data Source Name string which can be passed in to a script as a parameter. For example:</p>

<pre>    dbi:DriverName(Profile=&gt;2):dbname
    dbi:DriverName(Profile=&gt;{Username}:!Statement/MyProfiler/Foo:42):dbname
</pre>
<p>And also, if the &quot;DBI_PROFILE&quot; environment variable is set then The DBI arranges for every driver handle to share the same profile object. When perl exits a single profile summary will be generated that reflects (as nearly as practical) the total use of the DBI by the application.</p> <h2>THE PROFILE OBJECT</h2>
<p>The DBI core expects the Profile attribute value to be a hash reference and if the following values don't exist it will create them as needed:</p> <h3>Data</h3>
<p>A reference to a hash containing the collected profile data.</p> <h3>Path</h3>
<p>The Path value is a reference to an array. Each element controls the value to use at the corresponding level of the profile Data tree.</p>
<p>If the value of Path is anything other than an array reference, it is treated as if it was:</p>

<pre>        [ '!Statement' ]
</pre>
<p>The elements of Path array can be one of the following types:</p>
<p><i>Special Constant</i></p>
<p><b>!Statement</b></p>
<p>Use the current Statement text. Typically that's the value of the Statement attribute for the handle the method was called with. Some methods, like <b>commit()</b> and <b>rollback()</b>, are unrelated to a particular statement. For those methods !Statement records an empty string.</p>
<p>For statement handles this is always simply the string that was given to <b>prepare()</b> when the handle was created. For database handles this is the statement that was last prepared or executed on that database handle. That can lead to a little 'fuzziness' because, for example, calls to the <b>quote()</b> method to build a new statement will typically be associated with the previous statement. In practice this isn't a significant issue and the dynamic Path mechanism can be used to setup your own rules.</p>
<p><b>!MethodName</b></p>
<p>Use the name of the DBI method that the profile sample relates to.</p>
<p><b>!MethodClass</b></p>
<p>Use the fully qualified name of the DBI method, including the package, that the profile sample relates to. This shows you where the method was implemented. For example:</p>

<pre>  'DBD::_::db::selectrow_arrayref' =&gt;
      0.022902s
  'DBD::mysql::db::selectrow_arrayref' =&gt;
      2.244521s / 99 = 0.022445s avg (first 0.022813s, min 0.022051s, max 0.028932s)
</pre>
<p>The &quot;DBD::_::db::selectrow_arrayref&quot; shows that the driver has inherited the selectrow_arrayref method provided by the DBI.</p>
<p>But you'll note that there is only one call to DBD::_::db::selectrow_arrayref but another 99 to DBD::mysql::db::selectrow_arrayref. Currently the first call doesn't record the true location. That may change.</p>
<p><b>!Caller</b></p>
<p>Use a string showing the filename and line number of the code calling the method.</p>
<p><b>!Caller2</b></p>
<p>Use a string showing the filename and line number of the code calling the method, as for !Caller, but also include filename and line number of the code that called that. Calls from DBI:: and DBD:: packages are skipped.</p>
<p><b>!File</b></p>
<p>Same as !Caller above except that only the filename is included, not the line number.</p>
<p><b>!File2</b></p>
<p>Same as !Caller2 above except that only the filenames are included, not the line number.</p>
<p><b>!Time</b></p>
<p>Use the current value of <b>time()</b>. Rarely used. See the more useful &quot;!Time~N&quot; below.</p>
<p><b>!Time~N</b></p>
<p>Where &quot;N&quot; is an integer. Use the current value of <b>time()</b> but with reduced precision. The value used is determined in this way:</p>

<pre>    int( time() / N ) * N
</pre>
<p>This is a useful way to segregate a profile into time slots. For example:</p>

<pre>    [ '!Time~60', '!Statement' ]
</pre>
<p><i>Code Reference</i></p>
<p>The subroutine is passed the handle it was called on and the DBI method name. The current Statement is in $_. The statement string should not be modified, so most subs start with &quot;local $_ = $_;&quot;.</p>
<p>The list of values it returns is used at that point in the Profile Path. Any undefined values are treated as the string &quot;&quot;undef&quot;&quot;.</p>
<p>The sub can 'veto' (reject) a profile sample by including a reference to undef (&quot;\undef&quot;) in the returned list. That can be useful when you want to only profile statements that match a certain pattern, or only profile certain methods.</p>
<p><i>Subroutine Specifier</i></p>
<p>A Path element that begins with '&quot;&amp;&quot;' is treated as the name of a subroutine in the DBI::ProfileSubs namespace and replaced with the corresponding code reference.</p>
<p>Currently this only works when the Path is specified by the &quot;DBI_PROFILE&quot; environment variable.</p>
<p>Also, currently, the only subroutine in the DBI::ProfileSubs namespace is '&amp;norm_std_n3'. That's a very handy subroutine when profiling code that doesn't use placeholders. See DBI::ProfileSubs for more information.</p>
<p><i>Attribute Specifier</i></p>
<p>A string enclosed in braces, such as '&quot;{Username}&quot;', specifies that the current value of the corresponding database handle attribute should be used at that point in the Path.</p>
<p><i>Reference to a Scalar</i></p>
<p>Specifies that the current value of the referenced scalar be used at that point in the Path. This provides an efficient way to get 'contextual' values into your profile.</p>
<p><i>Other Values</i></p>
<p>Any other values are stringified and used literally.</p>
<p>(References, and values that begin with punctuation characters are reserved.)</p> <h2>REPORTING</h2> <h3>Report Format</h3>
<p>The current accumulated profile data can be formatted and output using</p>

<pre>    print $h-&gt;{Profile}-&gt;format;
</pre>
<p>To discard the profile data and start collecting fresh data you can do:</p>

<pre>    $h-&gt;{Profile}-&gt;{Data} = undef;
</pre>
<p>The default results format looks like this:</p>

<pre>  DBI::Profile: 0.001015s 42.7% (5 calls) programname @ YYYY-MM-DD HH:MM:SS
  '' =&gt;
      0.000024s / 2 = 0.000012s avg (first 0.000015s, min 0.000009s, max 0.000015s)
  'SELECT mode,size,name FROM table' =&gt;
      0.000991s / 3 = 0.000330s avg (first 0.000678s, min 0.000009s, max 0.000678s)
</pre>
<p>Which shows the total time spent inside the DBI, with a count of the total number of method calls and the name of the script being run, then a formatted version of the profile data tree.</p>
<p>If the results are being formatted when the perl process is exiting (which is usually the case when the DBI_PROFILE environment variable is used) then the percentage of time the process spent inside the DBI is also shown. If the process is not exiting then the percentage is calculated using the time between the first and last call to the DBI.</p>
<p>In the example above the paths in the tree are only one level deep and use the Statement text as the value (that's the default behaviour).</p>
<p>The merged profile data at the 'leaves' of the tree are presented as total time spent, count, average time spent (which is simply total time divided by the count), then the time spent on the first call, the time spent on the fastest call, and finally the time spent on the slowest call.</p>
<p>The 'avg', 'first', 'min' and 'max' times are not particularly useful when the profile data path only contains the statement text. Here's an extract of a more detailed example using both statement text and method name in the path:</p>

<pre>  'SELECT mode,size,name FROM table' =&gt;
      'FETCH' =&gt;
          0.000076s
      'fetchrow_hashref' =&gt;
          0.036203s / 108 = 0.000335s avg (first 0.000490s, min 0.000152s, max 0.002786s)
</pre>
<p>Here you can see the 'avg', 'first', 'min' and 'max' for the 108 calls to <b>fetchrow_hashref()</b> become rather more interesting. Also the data for FETCH just shows a time value because it was only called once.</p>
<p>Currently the profile data is output sorted by branch names. That may change in a later version so the leaf nodes are sorted by total time per leaf node.</p> <h3>Report Destination</h3>
<p>The default method of reporting is for the DESTROY method of the Profile object to format the results and write them using:</p>

<pre>    DBI-&gt;trace_msg($results, 0);  # see $ON_DESTROY_DUMP below
</pre>
<p>to write them to the DBI <b>trace()</b> filehandle (which defaults to STDERR). To direct the DBI trace filehandle to write to a file without enabling tracing the <b>trace()</b> method can be called with a trace level of 0. For example:</p>

<pre>    DBI-&gt;trace(0, $filename);
</pre>
<p>The same effect can be achieved without changing the code by setting the &quot;DBI_TRACE&quot; environment variable to &quot;0=filename&quot;.</p>
<p>The $DBI::Profile::ON_DESTROY_DUMP variable holds a code ref that's called to perform the output of the formatted results. The default value is:</p>

<pre>  $ON_DESTROY_DUMP = sub { DBI-&gt;trace_msg($results, 0) };
</pre>
<p>Apart from making it easy to send the dump elsewhere, it can also be useful as a simple way to disable dumping results.</p> <h2>CHILD HANDLES</h2>
<p>Child handles inherit a reference to the Profile attribute value of their parent. So if profiling is enabled for a database handle then by default the statement handles created from it all contribute to the same merged profile data tree.</p> <h2>PROFILE OBJECT METHODS</h2> <h3>format</h3>
<p>See &quot;REPORTING&quot;.</p> <h3>as_node_path_list</h3>
<pre>  @ary = $dbh-&gt;{Profile}-&gt;as_node_path_list();
  @ary = $dbh-&gt;{Profile}-&gt;as_node_path_list($node, $path);
</pre>
<p>Returns the collected data ($dbh-&gt;{Profile}{Data}) restructured into a list of array refs, one for each leaf node in the Data tree. This 'flat' structure is often much simpler for applications to work with.</p>
<p>The first element of each array ref is a reference to the leaf node. The remaining elements are the 'path' through the data tree to that node.</p>
<p>For example, given a data tree like this:</p>

<pre>    {key1a}{key2a}[node1]
    {key1a}{key2b}[node2]
    {key1b}{key2a}{key3a}[node3]
</pre>
<p>The <b>as_node_path_list()</b> method will return this list:</p>

<pre>    [ [node1], 'key1a', 'key2a' ]
    [ [node2], 'key1a', 'key2b' ]
    [ [node3], 'key1b', 'key2a', 'key3a' ]
</pre>
<p>The nodes are ordered by key, depth-first.</p>
<p>The $node argument can be used to focus on a sub-tree. If not specified it defaults to $dbh-&gt;{Profile}{Data}.</p>
<p>The $path argument can be used to specify a list of path elements that will be added to each element of the returned list. If not specified it defaults to a ref to an empty array.</p> <h3>as_text</h3>
<pre>  @txt = $dbh-&gt;{Profile}-&gt;as_text();
  $txt = $dbh-&gt;{Profile}-&gt;as_text({
      node      =&gt; undef,
      path      =&gt; [],
      separator =&gt; &quot; &gt; &quot;,
      format    =&gt; '%1$s: %11$fs / %10$d = %2$fs avg (first %12$fs, min %13$fs, max %14$fs)'.&quot;\n&quot;;
      sortsub   =&gt; sub { ... },
  );
</pre>
<p>Returns the collected data ($dbh-&gt;{Profile}{Data}) reformatted into a list of formatted strings. In scalar context the list is returned as a single concatenated string.</p>
<p>A hashref can be used to pass in arguments, the default values are shown in the example above.</p>
<p>The &quot;node&quot; and &lt;path&gt; arguments are passed to <b>as_node_path_list()</b>.</p>
<p>The &quot;separator&quot; argument is used to join the elements of the path for each leaf node.</p>
<p>The &quot;sortsub&quot; argument is used to pass in a ref to a sub that will order the list. The subroutine will be passed a reference to the array returned by <b>as_node_path_list()</b> and should sort the contents of the array in place. The return value from the sub is ignored. For example, to sort the nodes by the second level key you could use:</p>

<pre>  sortsub =&gt; sub { my $ary=shift; @$ary = sort { $a-&gt;[2] cmp $b-&gt;[2] } @$ary }
</pre>
<p>The &quot;format&quot; argument is a &quot;sprintf&quot; format string that specifies the format to use for each leaf node. It uses the explicit format parameter index mechanism to specify which of the arguments should appear where in the string. The arguments to sprintf are:</p>

<pre>     1:  path to node, joined with the separator
     2:  average duration (total duration/count)
         (3 thru 9 are currently unused)
    10:  count
    11:  total duration
    12:  first duration
    13:  smallest duration
    14:  largest duration
    15:  time of first call
    16:  time of first call
</pre> <h2>CUSTOM DATA MANIPULATION</h2>
<p>Recall that &quot;$h-&gt;{Profile}-&gt;{Data}&quot; is a reference to the collected data. Either to a 'leaf' array (when the Path is empty, i.e., DBI_PROFILE env var is 1), or a reference to hash containing values that are either further hash references or leaf array references.</p>
<p>Sometimes it's useful to be able to summarise some or all of the collected data. The <b>dbi_profile_merge_nodes()</b> function can be used to merge leaf node values.</p> <h3>dbi_profile_merge_nodes</h3>
<pre>  use DBI qw(dbi_profile_merge_nodes);
  $time_in_dbi = dbi_profile_merge_nodes(my $totals=[], @$leaves);
</pre>
<p>Merges profile data node. Given a reference to a destination array, and zero or more references to profile data, merges the profile data into the destination array. For example:</p>

<pre>  $time_in_dbi = dbi_profile_merge_nodes(
      my $totals=[],
      [ 10, 0.51, 0.11, 0.01, 0.22, 1023110000, 1023110010 ],
      [ 15, 0.42, 0.12, 0.02, 0.23, 1023110005, 1023110009 ],
  );
</pre>
<p>$totals will then contain</p>

<pre>  [ 25, 0.93, 0.11, 0.01, 0.23, 1023110000, 1023110010 ]
</pre>
<p>and $time_in_dbi will be 0.93;</p>
<p>The second argument need not be just leaf nodes. If given a reference to a hash then the hash is recursively searched for leaf nodes and all those found are merged.</p>
<p>For example, to get the time spent 'inside' the DBI during an http request, your logging code run at the end of the request (i.e. mod_perl LogHandler) could use:</p>

<pre>  my $time_in_dbi = 0;
  if (my $Profile = $dbh-&gt;{Profile}) { # if DBI profiling is enabled
      $time_in_dbi = dbi_profile_merge_nodes(my $total=[], $Profile-&gt;{Data});
      $Profile-&gt;{Data} = {}; # reset the profile data
  }
</pre>
<p>If profiling has been enabled then $time_in_dbi will hold the time spent inside the DBI for that handle (and any other handles that share the same profile data) since the last request.</p>
<p>Prior to DBI 1.56 the <b>dbi_profile_merge_nodes()</b> function was called <b>dbi_profile_merge()</b>. That name still exists as an alias.</p> <h2>CUSTOM DATA COLLECTION</h2> <h3>Using The Path Attribute</h3>
<pre>  XXX example to be added later using a selectall_arrayref call
  XXX nested inside a fetch loop where the first column of the
  XXX outer loop is bound to the profile Path using
  XXX bind_column(1, \${ $dbh-&gt;{Profile}-&gt;{Path}-&gt;[0] })
  XXX so you end up with separate profiles for each loop
  XXX (patches welcome to add this to the docs :)
</pre> <h3>Adding Your Own Samples</h3>
<p>The <b>dbi_profile()</b> function can be used to add extra sample data into the profile data tree. For example:</p>

<pre>    use DBI;
    use DBI::Profile (dbi_profile dbi_time);
    my $t1 = dbi_time(); # floating point high-resolution time
    ... execute code you want to profile here ...
    my $t2 = dbi_time();
    dbi_profile($h, $statement, $method, $t1, $t2);
</pre>
<p>The $h parameter is the handle the extra profile sample should be associated with. The $statement parameter is the string to use where the Path specifies !Statement. If $statement is undef then $h-&gt;{Statement} will be used. Similarly $method is the string to use if the Path specifies !MethodName. There is no default value for $method.</p>
<p>The $h-&gt;{Profile}{Path} attribute is processed by <b>dbi_profile()</b> in the usual way.</p>
<p>The $h parameter is usually a DBI handle but it can also be a reference to a hash, in which case the <b>dbi_profile()</b> acts on each defined value in the hash. This is an efficient way to update multiple profiles with a single sample, and is used by the DashProfiler module.</p> <h2>SUBCLASSING</h2>
<p>Alternate profile modules must subclass DBI::Profile to help ensure they work with future versions of the DBI.</p> <h2>CAVEATS</h2>
<p>Applications which generate many different statement strings (typically because they don't use placeholders) and profile with !Statement in the Path (the default) will consume memory in the Profile Data structure for each statement. Use a code ref in the Path to return an edited (simplified) form of the statement.</p>
<p>If a method throws an exception itself (not via RaiseError) then it won't be counted in the profile.</p>
<p>If a HandleError subroutine throws an exception (rather than returning 0 and letting RaiseError do it) then the method call won't be counted in the profile.</p>
<p>Time spent in DESTROY is added to the profile of the parent handle.</p>
<p>Time spent in DBI-&gt;*() methods is not counted. The time spent in the driver connect method, $drh-&gt;<b>connect()</b>, when it's called by DBI-&gt;connect is counted if the DBI_PROFILE environment variable is set.</p>
<p>Time spent fetching tied variables, $DBI::errstr, is counted.</p>
<p>Time spent in FETCH for $h-&gt;{Profile} is not counted, so getting the profile data doesn't alter it.</p>
<p>DBI::PurePerl does not support profiling (though it could in theory).</p>
<p>For asynchronous queries, time spent while the query is running on the backend is not counted.</p>
<p>A few platforms don't support the <b>gettimeofday()</b> high resolution time function used by the DBI (and available via the <b>dbi_time()</b> function). In which case you'll get integer resolution time which is mostly useless.</p>
<p>On Windows platforms the <b>dbi_time()</b> function is limited to millisecond resolution. Which isn't sufficiently fine for our needs, but still much better than integer resolution. This limited resolution means that fast method calls will often register as taking 0 time. And timings in general will have much more 'jitter' depending on where within the 'current millisecond' the start and end timing was taken.</p>
<p>This documentation could be more clear. Probably needs to be reordered to start with several examples and build from there. Trying to explain the concepts first seems painful and to lead to just as many forward references. (Patches welcome!)</p>
