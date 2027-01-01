---
title: "Template(3)"
name: "template"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template/"
description: "Template – Front-end module to the Template Toolkit"
---

<p>Template – Front-end module to the Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template;
    # some useful options (see below for full list)
    my $config = {
        INCLUDE_PATH =&gt; '/search/path',  # or list ref
        INTERPOLATE  =&gt; 1,               # expand "$var" in plain text
        POST_CHOMP   =&gt; 1,               # cleanup whitespace
        PRE_PROCESS  =&gt; 'header',        # prefix each template
        EVAL_PERL    =&gt; 1,               # evaluate Perl code blocks
    };
    # create Template object
    my $template = Template-&gt;new($config);
    # define template variables for replacement
    my $vars = {
        var1  =&gt; $value,
        var2  =&gt; \%hash,
        var3  =&gt; \@list,
        var4  =&gt; \&amp;code,
        var5  =&gt; $object,
    };
    # specify input filename, or file handle, text reference, etc.
    my $input = 'myfile.html';
    # process input template, substituting variables
    $template-&gt;process($input, $vars)
        || die $template-&gt;error();</code></pre><h2>DESCRIPTION</h2>
<p>This documentation describes the Template module which is the direct Perl interface into the Template Toolkit. It covers the use of the module and gives a brief summary of configuration options and template directives. Please see Template::Manual for the complete reference manual which goes into much greater depth about the features and use of the Template Toolkit. The Template::Tutorial is also available as an introductory guide to using the Template Toolkit.</p> <h2>METHODS</h2> <h3>new(\%config)</h3>
<p>The new() constructor method (implemented by the Template::Base base class) instantiates a new &quot;Template&quot; object. A reference to a hash array of configuration items may be passed as a parameter.</p>

<pre>    my $tt = Template-&gt;new({
        INCLUDE_PATH =&gt; '/usr/local/templates',
        EVAL_PERL    =&gt; 1,
    }) || die $Template::ERROR, &quot;\n&quot;;
</pre>
<p>A reference to a new &quot;Template&quot; object is returned, or undef on error. In the latter case, the error message can be retrieved by calling <b>error()</b> as a class method or by examining the $Template::ERROR package variable directly.</p>

<pre>    my $tt = Template-&gt;new(\%config)
        || die Template-&gt;error(), &quot;\n&quot;;
    my $tt = Template-&gt;new(\%config)
        || die $Template::ERROR, &quot;\n&quot;;
</pre>
<p>For convenience, configuration items may also be specified as a list of items instead of a hash array reference. These are automatically folded into a hash array by the constructor.</p>

<pre>    my $tt = Template-&gt;new(INCLUDE_PATH =&gt; '/tmp', POST_CHOMP =&gt; 1)
        || die $Template::ERROR, &quot;\n&quot;;
</pre> <h3>process($template, \%vars, $output, %options)</h3>
<p>The process() method is called to process a template. The first parameter indicates the input template as one of:</p>
<ul> <li>a filename relative to &quot;INCLUDE_PATH&quot;, if defined</li> <li>a reference to a text string containing the template text</li> <li>a file handle reference (e.g. &quot;IO::Handle&quot; or sub-class) or &quot;GLOB&quot; (e.g. &quot;\*STDIN&quot;), from which the template can be read.</li>
</ul>
<p>A reference to a hash array may be passed as the second parameter, containing definitions of template variables.</p>

<pre>    # filename
    $tt-&gt;process('welcome.tt2')
        || die $tt-&gt;error(), &quot;\n&quot;;
    # text reference
    $text = &quot;[% INCLUDE header %]\nHello world!\n[% INCLUDE footer %]&quot;;
    $tt-&gt;process(\$text)
        || die $tt-&gt;error(), &quot;\n&quot;;
    # file handle (GLOB)
    $tt-&gt;process(\*DATA)
        || die $tt-&gt;error(), &quot;\n&quot;;
    __END__
    [% INCLUDE header %]
    This is a template defined in the __END__ section which is
    accessible via the DATA &quot;file handle&quot;.
    [% INCLUDE footer %]
</pre>
<p>By default, the processed template output is printed to &quot;STDOUT&quot;. The process() method then returns 1 to indicate success. A third parameter may be passed to the process() method to specify a different output location. This value may be one of:</p>
<ul> <li>a plain string indicating a filename which will be opened (relative to &quot;OUTPUT_PATH&quot;, if defined) and the output written to</li> <li>a file GLOB opened ready for output</li> <li>a reference to a scalar (e.g. a text string) to which output/error is appended</li> <li>a reference to a subroutine which is called, passing the output as a parameter</li> <li>any object reference which implements a print() method (e.g. &quot;IO::Handle&quot;, &quot;Apache::Request&quot;, etc.) which will be called, passing the generated output as a parameter.</li>
</ul>
<p>Examples:</p>

<pre>    # output filename
    $tt-&gt;process('welcome.tt2', $vars, 'welcome.html')
        || die $tt-&gt;error(), &quot;\n&quot;;
    # reference to output subroutine
    sub myout {
        my $output = shift;
        ...
    }
    $tt-&gt;process('welcome.tt2', $vars, \&amp;myout)
        || die $tt-&gt;error(), &quot;\n&quot;;
    # reference to output text string
    my $output = '';
    $tt-&gt;process('welcome.tt2', $vars, \$output)
        || die $tt-&gt;error(), &quot;\n&quot;;
    print &quot;output: $output\n&quot;;
</pre>
<p>In an Apache/mod_perl handler:</p>

<pre>    sub handler {
        my $req = shift;
        # ...your code here...
        # direct output to Apache::Request via $req-&gt;print($output)
        $tt-&gt;process($file, $vars, $req) || do {
            $req-&gt;log_reason($tt-&gt;error());
            return SERVER_ERROR;
        };
        return OK;
    }
</pre>
<p>After the optional third output argument can come an optional reference to a hash or a list of &quot;(name, value)&quot; pairs providing further options for the output. The only option currently supported is &quot;binmode&quot; which, when set to any true value will ensure that files created (but not any existing file handles passed) will be set to binary mode.</p>

<pre>    # either: hash reference of options
    $tt-&gt;process($infile, $vars, $outfile, { binmode =&gt; 1 })
        || die $tt-&gt;error(), &quot;\n&quot;;
    # or: list of name, value pairs
    $tt-&gt;process($infile, $vars, $outfile, binmode =&gt; 1)
        || die $tt-&gt;error(), &quot;\n&quot;;
</pre>
<p>Alternately, the &quot;binmode&quot; argument can specify a particular IO layer such as &quot;:utf8&quot;.</p>

<pre>    $tt-&gt;process($infile, $vars, $outfile, binmode =&gt; ':utf8')
        || die $tt-&gt;error(), &quot;\n&quot;;
</pre>
<p>The &quot;OUTPUT&quot; configuration item can be used to specify a default output location other than &quot;\*STDOUT&quot;. The &quot;OUTPUT_PATH&quot; specifies a directory which should be prefixed to all output locations specified as filenames.</p>

<pre>    my $tt = Template-&gt;new({
        OUTPUT      =&gt; sub { ... },       # default
        OUTPUT_PATH =&gt; '/tmp',
    ...
    }) || die Template-&gt;error(), &quot;\n&quot;;
    # use default OUTPUT (sub is called)
    $tt-&gt;process('welcome.tt2', $vars)
        || die $tt-&gt;error(), &quot;\n&quot;;
    # write file to '/tmp/welcome.html'
    $tt-&gt;process('welcome.tt2', $vars, 'welcome.html')
        || die $tt-&gt;error(), &quot;\n&quot;;
</pre>
<p>The process() method returns 1 on success or &quot;undef&quot; on error. The error message generated in the latter case can be retrieved by calling the <b>error()</b> method. See also &quot;CONFIGURATION SUMMARY&quot; which describes how error handling may be further customised.</p> <h3><b>error()</b></h3>
<p>When called as a class method, it returns the value of the $ERROR package variable. Thus, the following are equivalent.</p>

<pre>    my $tt = Template-&gt;new()
        || die Template-&gt;error(), &quot;\n&quot;;
    my $tt = Template-&gt;new()
        || die $Template::ERROR, &quot;\n&quot;;
</pre>
<p>When called as an object method, it returns the value of the internal &quot;_ERROR&quot; variable, as set by an error condition in a previous call to <b>process()</b>.</p>

<pre>    $tt-&gt;process('welcome.tt2')
        || die $tt-&gt;error(), &quot;\n&quot;;
</pre>
<p>Errors are represented in the Template Toolkit by objects of the Template::Exception class. If the <b>process()</b> method returns a false value then the error() method can be called to return an object of this class. The <b>type()</b> and <b>info()</b> methods can called on the object to retrieve the error type and information string, respectively. The <b>as_string()</b> method can be called to return a string of the form &quot;$type - $info&quot;. This method is also overloaded onto the stringification operator allowing the object reference itself to be printed to return the formatted error string.</p>

<pre>    $tt-&gt;process('somefile') || do {
        my $error = $tt-&gt;error();
        print &quot;error type: &quot;, $error-&gt;type(), &quot;\n&quot;;
        print &quot;error info: &quot;, $error-&gt;info(), &quot;\n&quot;;
        print $error, &quot;\n&quot;;
    };
</pre> <h3><b>service()</b></h3>
<p>The &quot;Template&quot; module delegates most of the effort of processing templates to an underlying Template::Service object. This method returns a reference to that object.</p> <h3><b>context()</b></h3>
<p>The Template::Service module uses a core Template::Context object for runtime processing of templates. This method returns a reference to that object and is equivalent to &quot;$template-&gt;service-&gt;context()&quot;.</p> <h3>template($name)</h3>
<p>This method is a simple wrapper around the Template::Context method of the same name. It returns a compiled template for the source provided as an argument.</p> <h2>CONFIGURATION SUMMARY</h2>
<p>The following list gives a short summary of each Template Toolkit configuration option. See Template::Manual::Config for full details.</p> <h3>Template Style and Parsing Options</h3>
<p><i>ENCODING</i></p>
<p>Specifies the character encoding.</p>
<p><i>START_TAG, END_TAG</i></p>
<p>Define tokens that indicate start and end of directives (default: '&quot;[%&quot;' and '&quot;%]&quot;').</p>
<p><i>TAG_STYLE</i></p>
<p>Set &quot;START_TAG&quot; and &quot;END_TAG&quot; according to a pre-defined style (default: '&quot;template&quot;', as above).</p>
<p><i>PRE_CHOMP, POST_CHOMP</i></p>
<p>Removes whitespace before/after directives (default: 0/0).</p>
<p><i>TRIM</i></p>
<p>Remove leading and trailing whitespace from template output (default: 0).</p>
<p><i>INTERPOLATE</i></p>
<p>Interpolate variables embedded like $this or &quot;${this}&quot; (default: 0).</p>
<p><i>ANYCASE</i></p>
<p>Allow directive keywords in lower case (default: 0 - UPPER only).</p> <h3>Template Files and Blocks</h3>
<p><i>INCLUDE_PATH</i></p>
<p>One or more directories to search for templates.</p>
<p><i>DELIMITER</i></p>
<p>Delimiter for separating paths in &quot;INCLUDE_PATH&quot; (default: '&quot;:&quot;').</p>
<p><i>ABSOLUTE</i></p>
<p>Allow absolute file names, e.g. &quot;/foo/bar.html&quot; (default: 0).</p>
<p><i>RELATIVE</i></p>
<p>Allow relative filenames, e.g. &quot;../foo/bar.html&quot; (default: 0).</p>
<p><i>DEFAULT</i></p>
<p>Default template to use when another not found.</p>
<p><i>BLOCKS</i></p>
<p>Hash array pre-defining template blocks.</p>
<p><i>AUTO_RESET</i></p>
<p>Enabled by default causing &quot;BLOCK&quot; definitions to be reset each time a template is processed. Disable to allow &quot;BLOCK&quot; definitions to persist.</p>
<p><i>RECURSION</i></p>
<p>Flag to permit recursion into templates (default: 0).</p> <h3>Template Variables</h3>
<p><i>VARIABLES</i></p>
<p>Hash array of variables and values to pre-define in the stash.</p> <h3>Runtime Processing Options</h3>
<p><i>EVAL_PERL</i></p>
<p>Flag to indicate if &quot;PERL&quot;/&quot;RAWPERL&quot; blocks should be processed (default: 0).</p>
<p><i>PRE_PROCESS, POST_PROCESS</i></p>
<p>Name of template(s) to process before/after main template.</p>
<p><i>PROCESS</i></p>
<p>Name of template(s) to process instead of main template.</p>
<p><i>ERROR</i></p>
<p>Name of error template or reference to hash array mapping error types to templates.</p>
<p><i>OUTPUT</i></p>
<p>Default output location or handler.</p>
<p><i>OUTPUT_PATH</i></p>
<p>Directory into which output files can be written.</p>
<p><i>DEBUG</i></p>
<p>Enable debugging messages.</p> <h3>Caching and Compiling Options</h3>
<p><i>CACHE_SIZE</i></p>
<p>Maximum number of compiled templates to cache in memory (default: undef - cache all)</p>
<p><i>COMPILE_EXT</i></p>
<p>Filename extension for compiled template files (default: undef - don't compile).</p>
<p><i>COMPILE_DIR</i></p>
<p>Root of directory in which compiled template files should be written (default: undef - don't compile).</p> <h3>Plugins and Filters</h3>
<p><i>PLUGINS</i></p>
<p>Reference to a hash array mapping plugin names to Perl packages.</p>
<p><i>PLUGIN_BASE</i></p>
<p>One or more base classes under which plugins may be found.</p>
<p><i>LOAD_PERL</i></p>
<p>Flag to indicate regular Perl modules should be loaded if a named plugin can't be found (default: 0).</p>
<p><i>FILTERS</i></p>
<p>Hash array mapping filter names to filter subroutines or factories.</p> <h3>Customisation and Extension</h3>
<p><i>LOAD_TEMPLATES</i></p>
<p>List of template providers.</p>
<p><i>LOAD_PLUGINS</i></p>
<p>List of plugin providers.</p>
<p><i>LOAD_FILTERS</i></p>
<p>List of filter providers.</p>
<p><i>TOLERANT</i></p>
<p>Set providers to tolerate errors as declinations (default: 0).</p>
<p><i>SERVICE</i></p>
<p>Reference to a custom service object (default: Template::Service).</p>
<p><i>CONTEXT</i></p>
<p>Reference to a custom context object (default: Template::Context).</p>
<p><i>STASH</i></p>
<p>Reference to a custom stash object (default: Template::Stash).</p>
<p><i>PARSER</i></p>
<p>Reference to a custom parser object (default: Template::Parser).</p>
<p><i>GRAMMAR</i></p>
<p>Reference to a custom grammar object (default: Template::Grammar).</p> <h2>DIRECTIVE SUMMARY</h2>
<p>The following list gives a short summary of each Template Toolkit directive. See Template::Manual::Directives for full details.</p> <h3>GET</h3>
<p>Evaluate and print a variable or value.</p>

<pre>    [%   GET variable %]    # 'GET' keyword is optional
    [%       variable %]
    [%       hash.key %]
    [%         list.n %]
    [%     code(args) %]
    [% obj.meth(args) %]
    [%  &quot;value: $var&quot; %]
</pre> <h3>CALL</h3>
<p>As per GET but without printing result (e.g. call code)</p>

<pre>    [%  CALL variable %]
</pre> <h3>SET</h3>
<p>Assign a values to variables.</p>

<pre>    [% SET variable = value %]    # 'SET' also optional
    [%     variable = other_variable
           variable = 'literal text @ $100'
           variable = &quot;interpolated text: $var&quot;
           list     = [ val, val, val, val, ... ]
           list     = [ val..val ]
           hash     = { var =&gt; val, var =&gt; val, ... }
    %]
</pre> <h3>DEFAULT</h3>
<p>Like SET, but variables are only set if currently unset (i.e. have no true value).</p>

<pre>    [% DEFAULT variable = value %]
</pre> <h3>INSERT</h3>
<p>Insert a file without any processing performed on the contents.</p>

<pre>    [% INSERT legalese.txt %]
</pre> <h3>PROCESS</h3>
<p>Process another template file or block and insert the generated output. Any template BLOCKs or variables defined or updated in the &quot;PROCESS&quot;ed template will thereafter be defined in the calling template.</p>

<pre>    [% PROCESS template %]
    [% PROCESS template  var = val, ... %]
</pre> <h3>INCLUDE</h3>
<p>Similar to &quot;PROCESS&quot;, but using a local copy of the current variables. Any template &quot;BLOCK&quot;s or variables defined in the &quot;INCLUDE&quot;d template remain local to it.</p>

<pre>    [% INCLUDE template %]
    [% INCLUDE template  var = val, ... %]
</pre> <h3>WRAPPER</h3>
<p>The content between the &quot;WRAPPER&quot; and corresponding &quot;END&quot; directives is first evaluated, with the output generated being stored in the &quot;content&quot; variable. The named template is then process as per &quot;INCLUDE&quot;.</p>

<pre>    [% WRAPPER layout %]
       Some template markup [% blah %]...
    [% END %]
</pre>
<p>A simple <i>layout</i> template might look something like this:</p>

<pre>    Your header here...
    [% content %]
    Your footer here...
</pre> <h3>BLOCK</h3>
<p>Define a named template block for INCLUDE, PROCESS and WRAPPER to use.</p>

<pre>    [% BLOCK hello %]
       Hello World
    [% END %]
    [% INCLUDE hello %]
</pre> <h3>FOREACH</h3>
<p>Repeat the enclosed &quot;FOREACH&quot; ... &quot;END&quot; block for each value in the list.</p>

<pre>    [% FOREACH variable IN [ val, val, val ] %]    # either
    [% FOREACH variable IN list %]                 # or
       The variable is set to [% variable %]
    [% END %]
</pre> <h3>WHILE</h3>
<p>The block enclosed between &quot;WHILE&quot; and &quot;END&quot; block is processed while the specified condition is true.</p>

<pre>    [% WHILE condition %]
       content
    [% END %]
</pre> <h3>IF / UNLESS / ELSIF / ELSE</h3>
<p>The enclosed block is processed if the condition is true / false.</p>

<pre>    [% IF condition %]
       content
    [% ELSIF condition %]
     content
    [% ELSE %]
     content
    [% END %]
    [% UNLESS condition %]
       content
    [% # ELSIF/ELSE as per IF, above %]
       content
    [% END %]
</pre> <h3>SWITCH / CASE</h3>
<p>Multi-way switch/case statement.</p>

<pre>    [% SWITCH variable %]
    [%   CASE val1 %]
           content
    [%   CASE [ val2, val3 ] %]
           content
    [%   CASE %]         # or [% CASE DEFAULT %]
           content
    [% END %]
</pre> <h3>MACRO</h3>
<p>Define a named macro.</p>

<pre>    [% MACRO name &lt;directive&gt; %]
    [% MACRO name(arg1, arg2) &lt;directive&gt; %]
    ...
    [% name %]
    [% name(val1, val2) %]
</pre> <h3>FILTER</h3>
<p>Process enclosed &quot;FILTER&quot; ... &quot;END&quot; block then pipe through a filter.</p>

<pre>    [% FILTER name %]                       # either
    [% FILTER name( params ) %]             # or
    [% FILTER alias = name( params ) %]     # or
       content
    [% END %]
</pre> <h3>USE</h3>
<p>Load a plugin module (see &quot;Template::&lt;Manual::Plugins&quot;), or any regular Perl module when the &quot;LOAD_PERL&quot; option is set.</p>

<pre>    [% USE name %]                      # either
    [% USE name( params ) %]            # or
    [% USE var = name( params ) %]      # or
    ...
    [% name.method %]
    [% var.method %]
</pre> <h3>PERL / RAWPERL</h3>
<p>Evaluate enclosed blocks as Perl code (requires the &quot;EVAL_PERL&quot; option to be set).</p>

<pre>    [% PERL %]
     # perl code goes here
     $stash-&gt;set('foo', 10);
     print &quot;set 'foo' to &quot;, $stash-&gt;get('foo'), &quot;\n&quot;;
     print $context-&gt;include('footer', { var =&gt; $val });
    [% END %]
    [% RAWPERL %]
       # raw perl code goes here, no magic but fast.
       $output .= 'some output';
    [% END %]
</pre> <h3>TRY / THROW / CATCH / FINAL</h3>
<p>Exception handling.</p>

<pre>    [% TRY %]
     content
       [% THROW type info %]
    [% CATCH type %]
     catch content
       [% error.type %] [% error.info %]
    [% CATCH %] # or [% CATCH DEFAULT %]
     content
    [% FINAL %]
       this block is always processed
    [% END %]
</pre> <h3>NEXT</h3>
<p>Jump straight to the next item in a &quot;FOREACH&quot; or &quot;WHILE&quot; loop.</p>

<pre>    [% NEXT %]
</pre> <h3>LAST</h3>
<p>Break out of &quot;FOREACH&quot; or &quot;WHILE&quot; loop.</p>

<pre>    [% LAST %]
</pre> <h3>RETURN</h3>
<p>Stop processing current template and return to including templates.</p>

<pre>    [% RETURN %]
</pre> <h3>STOP</h3>
<p>Stop processing all templates and return to caller.</p>

<pre>    [% STOP %]
</pre> <h3>TAGS</h3>
<p>Define new tag style or characters (default: &quot;[%&quot; &quot;%]&quot;).</p>

<pre>    [% TAGS html %]
    [% TAGS &lt;!-- --&gt; %]
</pre> <h3>COMMENTS</h3>
<p>Ignored and deleted.</p>

<pre>    [% # this is a comment to the end of line
       foo = 'bar'
    %]
    [%# placing the '#' immediately inside the directive
        tag comments out the entire directive
    %]
</pre> <h2>SOURCE CODE REPOSITORY</h2>
<p>The source code for the Template Toolkit is held in a public git repository on Github: &lt;https://github.com/cpan-authors/Template2&gt;</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>VERSION</h2>
<p>Template Toolkit version 3.106, released on May 25 2026.</p> <h2>SUPPORT</h2>
<p>The Template Toolkit mailing list provides a forum for discussing issues relating to the use and abuse of the Template Toolkit. There are a number of knowledgeable and helpful individuals who frequent the list (including the author) who can often offer help or suggestions. Please respect their time and patience by checking the documentation and/or mailing list archives before asking questions that may already have been answered.</p>
<p>To subscribe to the mailing list, send an email to:</p>

<pre>    template-toolkit+subscribe@groups.io
</pre>
<p>You can also use the web interface:</p>

<pre>    https://groups.io/g/template-toolkit
</pre>
<p>For information about commercial support and consultancy for the Template Toolkit, please contact the author.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
