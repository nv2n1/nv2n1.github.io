---
title: "Rex::Commands::File(3)"
name: "rex-commands-file"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-file/"
description: "Rex::Commands::File – Transparent File Manipulation"
---

<p>Rex::Commands::File – Transparent File Manipulation</p> <h2>DESCRIPTION</h2>
<p>With this module you can manipulate files.</p> <h2>SYNOPSIS</h2>
<pre><code> task "read_passwd", "server01", sub {
   my $fh = file_read "/etc/passwd";
   for my $line ($fh-&gt;read_all) {
     print $line;
   }
   $fh-&gt;close;
 };
 task "read_passwd2", "server01", sub {
   say cat "/etc/passwd";
 };
 task "write_passwd", "server01", sub {
   my $fh = file_write "/etc/passwd";
   $fh-&gt;write("root:*:0:0:root user:/root:/bin/sh\n");
   $fh-&gt;close;
 };
 delete_lines_matching "/var/log/auth.log", matching =&gt; "root";
 delete_lines_matching "/var/log/auth.log", matching =&gt; qr{Failed};
 delete_lines_matching "/var/log/auth.log",
                matching =&gt; "root", qr{Failed}, "nobody";
 file "/path/on/the/remote/machine",
   source =&gt; "/path/on/local/machine";
 file "/path/on/the/remote/machine",
   content =&gt; "foo bar";
 file "/path/on/the/remote/machine",
   source =&gt; "/path/on/local/machine",
   owner  =&gt; "root",
   group  =&gt; "root",
   mode  =&gt; 400,
   on_change =&gt; sub { say shift, " was changed."; },
   on_no_change =&gt; sub { say shift, " wasn't changed."; };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>template($file [, %params])</h3>
<p>Parse a template and return the content.</p>
<p>By default, it uses Rex::Template. If any of the template_ng or 1.3 (or newer) feature flag is enabled, then Rex::Template::NG is used instead of this module (recommended).</p>
<p>For more advanced functionality, you may use your favorite template engine via the set_template_function configuration option.</p>
<p>Template variables may be passed either as hash or a hash reference. The following calls are equivalent:</p>

<pre> template( $template, variable =&gt; value );
 template( $template, { variable =&gt; value } );
</pre>
<p><i>List of exposed template variables</i></p>
<p>The following template variables are passed to the underlying templating engine, in order of precedence from low to high (variables of the same name are overridden by the next level aka &quot;last one wins&quot;):</p>
<dl> 
<dt>task parameters</dt> 
<dd>All task parameters coming from the command line via &quot;rex taskname --param=value&quot;, or from calling a task as a function, like taskname( { param =&gt; value } ).</dd> 
<dt>resource parameters</dt> 
<dd>All resource parameters as returned by &quot;Rex::Resource-&gt;get_current_resource()-&gt;get_all_parameters&quot;, when called inside a resource.</dd> 
<dt>explicit template variables</dt> 
<dd>All manually specified, explicit template variables passed to template().</dd> 
<dt>system information</dt> 
<dd>The results from all available Rex::Hardware modules as returned by &quot;Rex::Hardware-&gt;get('All')&quot;. <p>Pass &quot;__no_sys_info__ =&gt; TRUE&quot; as a template variable to disable including system information:</p>  <pre> my $content = template( $template, __no_sys_info__ =&gt; TRUE );
    </pre> </dd>
</dl>
<p><i>Embedded templates</i></p>
<p>Use &quot;__DATA__&quot; to embed templates at the end of the file. Prefix embedded template names with &quot;@&quot;. If embedding multiple templates, mark their end with @end.</p>
<p>Single template</p>

<pre> my $content = template( '@hello', name =&gt; 'world' ); # Hello, world!
 __DATA__
 @hello
 Hello, &lt;%= $name -%&gt;!
</pre>
<p>Multiple templates</p>
<p>Use @end to separate multiple templates inside &quot;__DATA__&quot;.</p>

<pre> my $content     = template( '@hello', name =&gt; 'world' ); # Hello, world!
 my $alternative = template( '@hi',    name =&gt; 'world' ); # Hi, world!
 __DATA__
 @hello
 Hello, &lt;%= $name -%&gt;!
 @end
 @hi
 Hi, &lt;%= $name -%&gt;!
 @end
</pre>
<p><i>File templates</i></p>

<pre> my $content = template(&quot;/files/templates/vhosts.tpl&quot;,
               name      =&gt; &quot;test.lan&quot;,
               webmaster =&gt; 'webmaster@test.lan');
</pre>
<p>The file name specified is subject to &quot;path_map&quot; processing as documented under the <b>file()</b> function to resolve to a physical file name.</p>
<p>In addition to the &quot;path_map&quot; processing, if the <b>-E</b> command line switch is used to specify an environment name, existence of a file ending with '.&lt;env&gt;' is checked and has precedence over the file without one, if it exists. E.g. if rex is started as:</p>

<pre> $ rex -E prod task1
</pre>
<p>then in task1 defined as:</p>

<pre> task &quot;task1&quot;, sub {
    say template(&quot;files/etc/ntpd.conf&quot;);
 };
</pre>
<p>will print the content of 'files/etc/ntpd.conf.prod' if it exists.</p>
<p>Note: the appended environment mechanism is always applied, after the 'path_map' mechanism, if that is configured.</p> <h3>file($file_name [, %options])</h3>
<p>This function is the successor of <i>install file</i>. Please use this function to upload files to your server.</p>

<pre> task &quot;prepare&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   file &quot;/file/on/remote/machine&quot;,
     source =&gt; &quot;/file/on/local/machine&quot;;
   file &quot;/etc/hosts&quot;,
     content =&gt; template(&quot;templates/etc/hosts.tpl&quot;),
     owner  =&gt; &quot;user&quot;,
     group  =&gt; &quot;group&quot;,
     mode   =&gt; 700,
     on_change =&gt; sub { say &quot;Something was changed.&quot; },
     on_no_change =&gt; sub { say &quot;Nothing has changed.&quot; };
   file &quot;/etc/motd&quot;,
     content =&gt; `fortune`;
   file &quot;/etc/named.conf&quot;,
     content    =&gt; template(&quot;templates/etc/named.conf.tpl&quot;),
     no_overwrite =&gt; TRUE;  # this file will not be overwritten if already exists.
   file &quot;/etc/httpd/conf/httpd.conf&quot;,
     source =&gt; &quot;/files/etc/httpd/conf/httpd.conf&quot;,
     on_change =&gt; sub { service httpd =&gt; &quot;restart&quot;; };
   file &quot;/etc/named.d&quot;,
     ensure =&gt; &quot;directory&quot;,  # this will create a directory
     owner  =&gt; &quot;root&quot;,
     group  =&gt; &quot;root&quot;;
   file &quot;/etc/motd&quot;,
     ensure =&gt; &quot;absent&quot;;   # this will remove the file or directory
 };
</pre>
<p>The first parameter is either a string or an array reference. In the latter case the function is called for all strings in the array. Therefore, the following constructs are equivalent:</p>

<pre>  file '/tmp/test1', ensure =&gt; 'directory';
  file '/tmp/test2', ensure =&gt; 'directory';
  file [ qw( /tmp/test1 /tmp/test2 ) ], ensure =&gt; 'directory'; # use array ref
  file [ glob('/tmp/test{1,2}') ], ensure =&gt; 'directory'; # explicit glob call for array contents
</pre>
<p>Use the glob carefully as <b>it can leak local filesystem information</b> (e.g. when using wildcards).</p>
<p>The <i>source</i> is subject to a path resolution algorithm. This algorithm can be configured using the <i>set</i> function to set the value of the <i>path_map</i> variable to a hash containing path prefixes as its keys. The associated values are arrays listing the prefix replacements in order of (decreasing) priority.</p>

<pre>  set &quot;path_map&quot;, {
    &quot;files/&quot; =&gt; [ &quot;files/{environment}/{hostname}/_root_/&quot;,
                  &quot;files/{environment}/_root_/&quot; ]
  };
</pre>
<p>With this configuration, the file &quot;files/etc/ntpd.conf&quot; will be probed for in the following locations:</p>

<pre> - files/{environment}/{hostname}/_root_/etc/ntpd.conf
 - files/{environment}/_root_/etc/ntpd.conf
 - files/etc/ntpd.conf
</pre>
<p>Furthermore, if a path prefix matches multiple prefix entries in 'path_map', e.g. &quot;files/etc/ntpd.conf&quot; matching both &quot;files/&quot; and &quot;files/etc/&quot;, the longer matching prefix(es) have precedence over shorter ones. Note that keys without a trailing slash (i.e. &quot;files/etc&quot;) will be treated as having a trailing slash when matching the prefix (&quot;files/etc/&quot;).</p>
<p>If no file is found using the above procedure and <i>source</i> is relative, it will search from the location of your <i>Rexfile</i> or the <i>.pm</i> file if you use Perl packages.</p>
<p>All the possible variables ('{environment}', '{hostname}', ...) are documented in the CMDB YAML documentation.</p>
<p><i>Hooks</i></p>
<p>This function supports the following hooks:</p>
<dl> 
<dt>before</dt> 
<dd>This gets executed before anything is done. All original parameters are passed to it, including the applied defaults (&quot;ensure =&gt; 'present'&quot;, resolved path for &quot;source&quot;). <p>The return value of this hook overwrites the original parameters of the function call.</p> </dd> 
<dt>before_change</dt> 
<dd>This gets executed right before the new file is written. All original parameters are passed to it, including the applied defaults (&quot;ensure =&gt; 'present'&quot;, resolved path for &quot;source&quot;).</dd> 
<dt>after_change</dt> 
<dd>This gets executed right after the file is written. All original parameters, including the applied defaults (&quot;ensure =&gt; 'present'&quot;, resolved path for &quot;source&quot;), and any returned results are passed to it.</dd> 
<dt>after</dt> 
<dd>This gets executed right before the file() function returns. All original parameters, including the applied defaults (&quot;ensure =&gt; 'present'&quot;, resolved path for &quot;source&quot;), and any returned results are passed to it.</dd>
</dl> <h3>get_tmp_file_name($file_name)</h3>
<p>To avoid partial changes and to ensure atomic operations when managing files, Rex first creates a temporary file with the new content, then replaces the target file when necessary.</p>
<p>This function returns the name of the temporary file used for a given target file, which may prove useful in hooks.</p> <h3>file_write($file_name)</h3>
<p>This function opens a file for writing (it will truncate the file if it already exists). It returns a Rex::FS::File object on success.</p>
<p>On failure it will die.</p>

<pre> my $fh;
 eval {
   $fh = file_write(&quot;/etc/groups&quot;);
 };
 # catch an error
 if($@) {
   print &quot;An error occurred. $@.\n&quot;;
 }
 # work with the filehandle
 $fh-&gt;write(&quot;...&quot;);
 $fh-&gt;close;
</pre> <h3>file_append($file_name)</h3> <h3>file_read($file_name)</h3>
<p>This function opens a file for reading. It returns a Rex::FS::File object on success.</p>
<p>On failure it will die.</p>

<pre> my $fh;
 eval {
   $fh = file_read(&quot;/etc/groups&quot;);
 };
 # catch an error
 if($@) {
   print &quot;An error occurred. $@.\n&quot;;
 }
 # work with the filehandle
 my $content = $fh-&gt;read_all;
 $fh-&gt;close;
</pre> <h3>cat($file_name)</h3>
<p>This function returns the complete content of $file_name as a string.</p>

<pre> print cat &quot;/etc/passwd&quot;;
</pre> <h3>delete_lines_matching($file, $regexp)</h3>
<p>Delete lines that match $regexp in $file.</p>

<pre> task &quot;clean-logs&quot;, sub {
    delete_lines_matching &quot;/var/log/auth.log&quot; =&gt; &quot;root&quot;;
 };
</pre> <h3>delete_lines_according_to($search, $file [, @options])</h3>
<p>This is the successor of the <b>delete_lines_matching()</b> function. This function also allows the usage of on_change and on_no_change hooks.</p>
<p>It will search for $search in $file and remove the found lines. If on_change hook is present it will execute this if the file was changed.</p>

<pre> task &quot;cleanup&quot;, &quot;server1&quot;, sub {
   delete_lines_according_to qr{^foo:}, &quot;/etc/passwd&quot;,
    on_change =&gt; sub {
      say &quot;removed user foo.&quot;;
    };
 };
</pre> <h3>append_if_no_such_line($file, $new_line [, @regexp])</h3>
<p>Append $new_line to $file if none in @regexp is found. If no regexp is supplied, the line is appended unless there is already an identical line in $file.</p>

<pre> task &quot;add-group&quot;, sub {
   append_if_no_such_line &quot;/etc/groups&quot;, &quot;mygroup:*:100:myuser1,myuser2&quot;, on_change =&gt; sub { service sshd =&gt; &quot;restart&quot;; };
 };
</pre>
<p>Since 0.42 you can use named parameters as well</p>

<pre> task &quot;add-group&quot;, sub {
   append_if_no_such_line &quot;/etc/groups&quot;,
     line  =&gt; &quot;mygroup:*:100:myuser1,myuser2&quot;,
     regexp =&gt; qr{^mygroup},
     on_change =&gt; sub {
                say &quot;file was changed, do something.&quot;;
              };
   append_if_no_such_line &quot;/etc/groups&quot;,
     line  =&gt; &quot;mygroup:*:100:myuser1,myuser2&quot;,
     regexp =&gt; [qr{^mygroup:}, qr{^ourgroup:}]; # this is an OR
 };
</pre> <h3>append_or_amend_line($file, $line [, @regexp])</h3>
<p>Similar to append_if_no_such_line, but if the line in the regexp is found, it will be updated. Otherwise, it will be appended.</p>

<pre> task &quot;update-group&quot;, sub {
   append_or_amend_line &quot;/etc/groups&quot;,
     line  =&gt; &quot;mygroup:*:100:myuser3,myuser4&quot;,
     regexp =&gt; qr{^mygroup},
     on_change =&gt; sub {
       say &quot;file was changed, do something.&quot;;
     },
     on_no_change =&gt; sub {
       say &quot;file was not changed, do something.&quot;;
     };
 };
</pre> <h3>extract($file [, %options])</h3>
<p>This function extracts a file. The target directory optionally specified with the `to` option will be created automatically.</p>
<p>Supported formats are .box, .tar, .tar.gz, .tgz, .tar.Z, .tar.bz2, .tbz2, .zip, .gz, .bz2, .war, .jar.</p>

<pre> task prepare =&gt; sub {
   extract &quot;/tmp/myfile.tar.gz&quot;,
    owner =&gt; &quot;root&quot;,
    group =&gt; &quot;root&quot;,
    to   =&gt; &quot;/etc&quot;;
   extract &quot;/tmp/foo.tgz&quot;,
    type =&gt; &quot;tgz&quot;,
    mode =&gt; &quot;g+rwX&quot;;
 };
</pre>
<p>Can use the type=&gt; option if the file suffix has been changed. (types are tar, tgz, tbz, zip, gz, bz2)</p> <h3>sed($search, $replace, $file [, %options])</h3>
<p>Search some string in a file and replace it.</p>

<pre> task sar =&gt; sub {
   # this will work line by line
   sed qr{search}, &quot;replace&quot;, &quot;/var/log/auth.log&quot;;
   # to use it in a multiline way
   sed qr{search}, &quot;replace&quot;, &quot;/var/log/auth.log&quot;,
    multiline =&gt; TRUE;
 };
</pre>
<p>Like similar file management commands, it also supports &quot;on_change&quot; and &quot;on_no_change&quot; hooks.</p>
