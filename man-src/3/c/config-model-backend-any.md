---
title: "Config::Model::Backend::Any(3)"
name: "config-model-backend-any"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-any/"
description: "Config::Model::Backend::Any – Virtual class for other backends"
---

<p>Config::Model::Backend::Any – Virtual class for other backends</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> package Config::Model::Backend::Foo ;
 use Mouse ;
 extends 'Config::Model::Backend::Any';
 # mandatory
 sub read {
    my $self = shift ;
    my %args = @_ ;
    # args are:
    # root       =&gt; './my_test',  # fake root directory, used for tests
    # config_dir =&gt; /etc/foo',    # absolute path
    # file       =&gt; 'foo.conf',   # file name
    # file_path  =&gt; Path::Tiny object for './my_test/etc/foo/foo.conf'
    # check      =&gt; yes|no|skip
    return 0 unless $args{file_path}-&gt;exists ; # or die, your choice
    # read the file line by line
    # we assume the file contain lines like 'key=value'
    foreach ($args{file_path}-&gt;lines_utf8) {
        chomp ;   # remove trailing \n
        s/#.*// ; # remove any comment
        next unless /\S/; # skip blank line
        # $data is 'foo=bar' which is compatible with load
        $self-&gt;node-&gt;load(steps =&gt; $_, check =&gt; $args{check} ) ;
    }
    return 1 ;
 }
 # mandatory
 sub write {
    my $self = shift ;
    my %args = @_ ;
    # args are:
    # root       =&gt; './my_test',  # fake root directory, used for tests
    # config_dir =&gt; /etc/foo',    # absolute path
    # file       =&gt; 'foo.conf',   # file name
    # file_path  =&gt; Path::Tiny object for './my_test/etc/foo/foo.conf'
    # check      =&gt; yes|no|skip
    # read the content of the configuration tree
    my @lines;
    foreach my $elt ($self-&gt;node-&gt;children) {
        # read the value from element $elt
        my $v = $self-&gt;node-&gt;grab_value($elt) ;
        # write value in file
        push @lines,qq!$elt="$v"\n! if defined $v ;
    }
    $args{file_path}-&gt;spew_utf8(@lines);
    return 1;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Some application have configuration files with a syntax which is not supported by existing &quot;Config::Model::Backend::*&quot; classes.</p>
<p>In this case a new backend must be written. &quot;Config::Model::Backend::Any&quot; was created to facilitate this task.</p>
<p>The new backend class must use Mouse and must extends (inherit) &quot;Config::Model::Backend::Any&quot;.</p> <h2>How to write your own backend</h2> <h3>Declare the new backend in a node of the model</h3>
<p>As explained in &quot;Backend specification&quot; in Config::Model::BackendMgr, the new backend must be declared as an attribute of a Config::Model::Node specification.</p>
<p>Let's say your new backend is &quot;Config::Model::Backend::Foo&quot;. This new backend can be specified with:</p>

<pre> rw_config  =&gt; {
    backend    =&gt; 'Foo' , # can also be 'foo'
    config_dir =&gt; '/etc/cfg_dir'
    file       =&gt; 'foo.conf', # optional
 }
</pre>
<p>(The backend class name is constructed with ucfirst($backend_name))</p>
<p>&quot;rw_config&quot; can also have custom parameters that are passed verbatim to &quot;Config::Model::Backend::Foo&quot; methods:</p>

<pre> rw_config  =&gt; {
    backend    =&gt; 'Foo' , # can also be 'foo'
    config_dir =&gt; '/etc/cfg_dir'
    file       =&gt; 'foo.conf', # optional
    my_param   =&gt; 'my_value',
 }
</pre>
<p>&quot;Config::Model::Backend::Foo&quot; class must inherit (extend) Config::Model::Backend::Any and is expected to provide the following methods:</p>
<dl> 
<dt>read</dt> 
<dd>&quot;read&quot; is called with the following parameters:  <pre> %custom_parameters,       # e.g. my_param   =&gt; 'my_value' in the example above
 object     =&gt; $obj,         # Config::Model::Node object
 root       =&gt; $root_dir,  # fake root directory, used for tests
 backend    =&gt; $backend,   # backend name
 config_dir =&gt; $read_dir,  # path below root
 file       =&gt; 'foo.conf', # file name
 file_path  =&gt; $full_name, # Path::Tiny object
 check      =&gt; [yes|no|skip]
    </pre> <p>The IO::File object is undef if the file cannot be read.</p> <p>This method must return 1 if the read was successful, 0 otherwise.</p> <p>Following the &quot;my_param&quot; example above, %custom_parameters contains &quot; ( 'my_param' , 'my_value' ) &quot;, so read() is called with &quot;root&quot;, &quot;config_dir&quot;, &quot;file_path&quot; <b>and</b> &quot;my_param =&gt; 'my_value'&quot;.</p> </dd> 
<dt>write</dt> 
<dd>&quot;write&quot; is called with the following parameters:  <pre> %$custom_parameters,         # e.g. my_param   =&gt; 'my_value' in the example above
 object      =&gt; $obj,         # Config::Model::Node object
 root        =&gt; $root_dir,    # fake root directory, used for tests
 auto_create =&gt; $auto_create, # boolean specified in backend declaration
 auto_delete =&gt; $auto_delete, # boolean specified in backend declaration
 backend     =&gt; $backend,     # backend name
 config_dir  =&gt; $write_dir,   # override from instance
 file        =&gt; 'foo.conf',   # file name
 file_path   =&gt; $full_name, # full file name (root+path+file)
 write       =&gt; 1,            # always
 check       =&gt; [ yes|no|skip] ,
 backup      =&gt; [ undef || '' || suffix ] # backup strategy required by user
    </pre> <p>The IO::File object is undef if the file cannot be written to.</p> <p>This method must return 1 if the write was successful, 0 otherwise</p> </dd>
</dl> <h3>How to test your new backend</h3>
<p>Using Config::Model::Tester, you can test your model with your backend following the instructions given in Config::Model::Tester.</p>
<p>You can also test your backend with a minimal model (and Config::Model::Tester). In this case, you need to specify a small model to test in a &quot;*-test-conf.pl&quot; file. See the IniFile backend test &lt;https://github.com/dod38fr/config-model/blob/master/t/model_tests.d/backend-ini-test-conf.pl&gt; for an example and its examples files &lt;https://github.com/dod38fr/config-model/tree/master/t/model_tests.d/backend-ini-examples&gt;.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>The constructor should be used only by Config::Model::Node.</p>
<p>Parameter:</p>
<dl> 
<dt>node</dt> 
<dd>Calling node object. Node ref is weakened,</dd> 
<dt>name</dt> 
<dd>Backend name</dd> 
<dt>auto_create</dt> 
<dd>Boolean. Set to true to create the configuration file if this one is missing (default 0)</dd> 
<dt>auto_delete</dt> 
<dd>Boolean. Set to true to remove the configuration file if this one no longer contain configuration information. (default 0)</dd>
</dl> <h2>Methods to override</h2> <h3>annotation</h3>
<p>Whether the backend supports reading and writing annotation (a.k.a comments). Default is 0. Override this method to return 1 if your backend supports annotations.</p> <h3>read</h3>
<p>Read the configuration file. This method must be overridden.</p> <h3>write</h3>
<p>Write the configuration file. This method must be overridden.</p> <h2>Methods</h2> <h3>node</h3>
<p>Return the node (a Config::Model::Node) holding this backend.</p> <h3>instance</h3>
<p>Return the instance (a Config::Model::Instance) holding this configuration.</p> <h3>show_message</h3>
<p>Parameters: &quot;( string )&quot;</p>
<p>Show a message to STDOUT (unless overridden). Delegated to &quot;show_message&quot; in Config::Model::Instance.</p> <h3>read_global_comments</h3>
<p>Parameters:</p>
<ul> <li>array ref of string containing the lines to be parsed</li> <li>A string to specify how a comment is started. Each character is recognized as a comment starter (e.g '&quot;#;&quot;' allow a comment to begin with '&quot;#&quot;' or '&quot;;&quot;')</li>
</ul>
<p>Read the global comments (i.e. the first block of comments until the first blank or non comment line) and store them as root node annotation. Note that the global comment must be separated from the first data line by a blank line.</p>
<p>Example:</p>

<pre> $self-&gt;read_global_comments( \@lines, ';');
 $self-&gt;read_global_comments( \@lines, '#;');
</pre> <h3>associates_comments_with_data</h3>
<p>Parameters:</p>
<ul> <li>array ref of string containing the lines to be parsed</li> <li>A string to specify how a comment is started. Each character is recognized as a comment starter (e.g '&quot;#;&quot;' allow a comment to begin with '&quot;#&quot;' or '&quot;;&quot;')</li>
</ul>
<p>This method extracts comments from the passed lines and associate them with actual data found in the file lines. Data is associated with comments preceding or on the same line as the data. Returns a list of [ data, comment ].</p>
<p>Example:</p>

<pre>  my @lines = (
    '# Foo comments',
    'foo= 1',
    'Baz = 0 # Baz comments'
  );
  my @res = $self-&gt;associates_comments_with_data( \@lines, '#')
  # @res is:
  # ( [ 'foo= 1', 'Foo comments' ] , [ 'Baz = 0' , 'Baz comments' ] )
</pre> <h3>write_global_comments</h3>
<p>Return a string containing global comments using data from configuration root annotation.</p>
<p>Requires one parameter: comment_char (e.g &quot;#&quot; or '//' )</p>
<p>Example:</p>

<pre>  my $str = $self-&gt;write_global_comments('#')
</pre> <h3>write_data_and_comments</h3>
<p>Returns a string containing comments (stored in annotation) and corresponding data. Comments are written before the data. If a data is undef, the comment is written on its own line.</p>
<p>Positional parameters are &quot;( comment_char , data1, comment1, data2, comment2 ...)&quot;</p>
<p>Example:</p>

<pre> print $self-&gt;write_data_and_comments('#', 'foo', 'foo comment', undef, 'lone comment','bar')
 # returns &quot;# foo comment\nfoo\n#lon
</pre>
<p>Use &quot;undef&quot; as comment char if comments are not supported by the syntax of the configuration file. Comments will then be dropped.</p> <h2>Replacing a custom backend</h2>
<p>Custom backend are now deprecated and must be replaced with a class inheriting this module.</p>
<p>Please:</p>
<ul> <li>Rename your class to begin with &quot;Config::Model::Backend::&quot;</li> <li>Add &quot;use Mouse ;&quot; and &quot;extends 'Config::Model::Backend::Any';&quot; in the header of your custom class.</li> <li>Add &quot;my $self = shift;&quot; as the beginning of &quot;read&quot; and &quot;write&quot; functions... well... methods.</li>
</ul>
<p>Here's an example of such a change &lt;https://github.com/dod38fr/config-model/commit/c3b7007ad386cb2356c5ac1499fe51bdf492b19a&gt;.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Node,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
