---
title: "Mason::Manual::Syntax(3)"
name: "mason-manual-syntax"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-syntax/"
description: "Mason::Manual::Syntax – Mason component syntax reference"
---

<p>Mason::Manual::Syntax – Mason component syntax reference</p> <h2>DESCRIPTION</h2>
<p>A reference for all the syntax that can be used in components.</p> <h2>SUBSTITUTION TAGS</h2> <h3>&lt;% <i>expr</i> %&gt;</h3>
<p>Blocks of the form &quot;&lt;% expr %&gt;&quot; are replaced with the result of evaluating &quot;expr&quot; as a Perl expression in scalar context.</p>

<pre>    Hello, &lt;% $name %&gt;! The current time is &lt;% scalar(localtime) %&gt;.
</pre>
<p>Whitespace after '&lt;%' and before '%&gt;' is required. This gives us a little leeway in implementing variations on this tag in the future - it also just looks better.</p> <h3>&lt;% <i>expr</i> | <i>filter</i>,<i>filter</i>... %&gt;</h3>
<p>A filter list may appear after a &lt;&lt; | &gt;&gt; character in a substitution, containing one or more names separated by commas. The names are as filter methods on the current component class. The filters are applied to the result before it is output.</p>

<pre>    &lt;% $content | NoBlankLines,Trim %&gt;
</pre>
<p>See Mason::Manual::Filters for more information on filters.</p> <h2>PERL LINES</h2> <h3>%-lines</h3>
<p>Lines beginning with a single '%' are treated as Perl. The '%' must be followed by at least one whitespace character.</p>

<pre>    &lt;ul&gt;
    % foreach my $item (@items) {
    &lt;li&gt;&lt;% $item %&gt;&lt;/li&gt;
    % }
    &lt;/ul&gt;
    % if ($.logged_in) {
    &lt;div class=&quot;welcome&quot;&gt;
       Welcome, &lt;% $.username %&gt;.
    &lt;/div&gt;
    % }
    % else {
    &lt;a href=&quot;/login&quot;&gt;Click here to log in&lt;/a&gt;
    % }
</pre> <h2>UNNAMED BLOCKS</h2>
<p>Blocks that do not take a name argument.</p> <h3>&lt;%class&gt;</h3>
<p>Contains Perl code code that executes once when the component is loaded, in the main body of the class outside of any methods. This is the place to use modules, declare attributes, and do other things on a class level.</p>

<pre>   &lt;%class&gt;
   &lt;/%class&gt;
</pre> <h3>&lt;%doc&gt;</h3>
<p>Text in this section is treated as a comment and ignored.</p>

<pre>    &lt;%doc&gt;
    Name: foo.mc
    Purpose: ...
    &lt;/%doc&gt;
</pre> <h3>&lt;%flags&gt;</h3>
<p>Specifies flags that affect the compilation of the component. Each flag is listed one per line in &quot;key =&gt; value&quot; form.</p>

<pre>    &lt;%flags&gt;
    extends =&gt; '/foo/bar'
    &lt;/%flags&gt;
</pre>
<p>The &quot;&lt;%flags&gt;&quot; block is extracted in a special first pass through the component, so that it can affect the remainder of the compilation.</p>
<p>The built-in flags are:</p>
<dl> 
<dt>extends</dt> 
<dd>Declares the component's superclass (another component). The path may be absolute as shown above, or relative to the component's path. This is the only way to declare the component's superclass; using an &quot;extends&quot; keyword directly will not work reliably. If not provided, the component's superclass is determined automatically via autobase components.</dd>
</dl>
<p>Plugins may implement additional flags.</p> <h3>&lt;%init&gt;</h3>
<p>Contains Perl code that is executed at the beginning of the current method. Equivalent to a &quot;&lt;%perl&gt;&quot; section at the top of the method.</p>

<pre>   &lt;%init&gt;
   my $article = MyApp::Article-&gt;find($.article_id);
   my $title = $article-&gt;title;
   &lt;/%init&gt;
</pre> <h3>&lt;%perl&gt;</h3>
<p>Contains Perl code that is executed in place. The return value, if any, is discarded. May appear anywhere in the text and any number of times.</p>

<pre>   &lt;%perl&gt;
   my $article = MyApp::Article-&gt;find($.article_id);
   my $title = $article-&gt;title;
   &lt;/%perl&gt;
</pre> <h3>&lt;%text&gt;</h3>
<p>Text in this section is printed as-is with all Mason syntax ignored.</p>

<pre>    &lt;%text&gt;
    % This is an example of a Perl line.
    &lt;% This is an example of an expression block. %&gt;
    &lt;/%text&gt;
</pre>
<p>This works for almost everything, but doesn't let you output &quot;&lt;/%text&gt;&quot; itself! When all else fails, use print:</p>

<pre>    % $m-&gt;print('The tags are &lt;%text&gt; and &lt;/%text&gt;.');
</pre> <h2>NAMED BLOCKS</h2>
<p>Blocks that take a name argument.</p> <h3>&lt;%method <i>name</i> <i>params</i>&gt;</h3>
<p>Creates a new method with the specified <i>name</i> and <i>params</i>. Uses Method::Signatures::Simple underneath, so $self and any other declared parameters are automatically shifted off of @_.</p>

<pre>   &lt;%method greet ($name, $color)&gt;
   &lt;div style=&quot;color: &lt;% $color %&gt;&quot;&gt;
      Hello, &lt;% $name %&gt;!
   &lt;/div&gt;
   &lt;/%method&gt;
</pre> <h3>&lt;%after <i>name</i>&gt;</h3> <h3>&lt;%augment <i>name</i>&gt;</h3> <h3>&lt;%around <i>name</i>&gt;</h3> <h3>&lt;%before <i>name</i>&gt;</h3> <h3>&lt;%override <i>name</i>&gt;</h3>
<p>Modifies a content-producing method with the specified <i>name</i>. See Moose::Manual::MethodModifiers for a description of each modifier.</p>
<p>$self is automatically shifted off for the body of &quot;&lt;%after&gt;&quot;, &quot;&lt;%augment&gt;&quot;, &quot;&lt;%before&gt;&quot; and &quot; &lt;%override&quot; &gt;. $orig and $self are automatically shifted off for the body of &quot;&lt;%around&gt;&quot;.</p>

<pre>    &lt;%after render&gt;
       &lt;% # Add analytics line after everything has rendered %&gt;
       &lt;&amp; /shared/google_analytics_line.mi &amp;&gt;
    &lt;/%after&gt;
    &lt;%augment wrap&gt;
      &lt;html&gt;
        &lt;body&gt;
          &lt;% inner() %&gt;
        &lt;/body&gt;
      &lt;/html&gt;
    &lt;/%augment&gt;
    &lt;%around navbar&gt;
      &lt;div class=&quot;navbar_special&quot;&gt;
        &lt;% $self-&gt;$orig() %&gt;
      &lt;/div&gt;
    &lt;/%around&gt;
    &lt;%override navbar&gt;
      &lt;% super() %&gt;
      &lt;a href=&quot;extra&quot;&gt;extra&lt;/a&gt;
    &lt;/%override&gt;
</pre> <h3>&lt;%filter <i>name</i> <i>params</i>&gt;</h3>
<p>Creates a filter method with the specified <i>name</i> and <i>params</i>. Works just like a &quot;&lt;%method&gt;&quot; block, except that you can call &quot;$yield-&gt;()&quot; to generate the original content. e.g.</p>

<pre>    &lt;%filter Row ($class)&gt;
    &lt;tr class=&quot;&lt;% $class %&gt;&quot;&gt;
    % foreach my $item (split(/\s/, $yield-&gt;())) {
       &lt;td&gt;&lt;% $item %&gt;&lt;/td&gt;
    % }
    &lt;/tr&gt;
    &lt;/%filter&gt;
    % $.Row('std') {{
    First Second Third
    % }}
</pre>
<p>generates</p>

<pre>    &lt;tr class=&quot;std&quot;&gt;
      &lt;td&gt;First&lt;/td&gt;
      &lt;td&gt;Second&lt;/td&gt;
      &lt;td&gt;Third&lt;/td&gt;
    &lt;/tr&gt;
</pre>
<p>See Mason::Manual::Filters for more information on filters.</p> <h2>CALLING COMPONENTS</h2> <h3>&lt;&amp; <i>path</i>, <i>args</i> &amp;&gt;</h3>
<pre>    &lt;&amp; /path/to/comp.mi, name=&gt;value, ... &amp;&gt;
</pre>
<p><i>path</i> is an absolute or relative component path. If the latter, it is considered relative to the location of the current component. <i>args</i> is a list of one or more name/value pairs.</p>
<p>The path may be a literal string (quotes optional) or a Perl expression that evaluates to a string. To eliminate the need for quotes in most cases, Mason employs some magic parsing: If the first character is one of &quot;[\w/\.]&quot;, comp_path is assumed to be a literal string running up to the first comma or &amp;&gt;. Otherwise, comp_path is evaluated as an expression.</p>
<p>Here are some examples:</p>

<pre>    # relative component paths
    &lt;&amp; topimage.mi &amp;&gt;
    &lt;&amp; tools/searchbox.mi &amp;&gt;
    # absolute component path
    &lt;&amp; /shared/masthead.mi, color=&gt;'salmon' &amp;&gt;
    # this component path MUST have quotes because it contains a comma
    &lt;&amp; &quot;sugar,eggs.mi&quot;, mix=&gt;1 &amp;&gt;
    # variable component path
    &lt;&amp; $comp &amp;&gt;
    # variable component and attributes
    &lt;&amp; $comp, %args &amp;&gt;
    # you can use arbitrary expression for component path, but it cannot
    # begin with a letter or number; delimit with () to remedy this
    &lt;&amp; (int(rand(2)) ? 'thiscomp.mi' : 'thatcomp.mi'), id=&gt;123 &amp;&gt;
</pre>
<p>You can also call components with the comp and scomp methods.</p> <h2>COMMENTS</h2> <h3>&lt;% # comment... %&gt;</h3>
<p>A &quot;&lt;% %&gt;&quot; tag is considered a comment if all of its lines are either whitespace, or begin with a '#' optionally preceded by whitespace. For example,</p>

<pre>    &lt;% # This is a single-line comment %&gt;
    &lt;%
       # This is a
       # multi-line comment
    %&gt;
</pre> <h3>% # comment</h3>
<p>Because a line beginning with &quot;%&quot; is treated as Perl, &quot;% #&quot; automatically works as a comment. However we prefer the &quot;&lt;% # comment %&gt;&quot; form over &quot;% #&quot;, because it stands out a little more as a comment and because it is more flexible with regards to preceding whitespace.</p> <h3>% if (0) { }</h3>
<p>Anything between these two lines</p>

<pre>   % if (0) {
   ...
   % }
</pre>
<p>will be skipped by Mason, including component calls. While we don't recomend this for comments per se, it is a useful notation for &quot;commenting out&quot; code that you don't want to run.</p> <h3>HTML/XML/... comments</h3>
<p>HTML and other markup languages will have their own comment markers, for example &quot;&lt;!-- --&gt;&quot;. Note two important differences with these comments versus the above comments:</p>
<ul> <li>They will be sent to the client and appear in the source of the page.</li> <li>They do not block component calls and other code from running, so don't try to use them to comment out code!  <pre>   &lt;!-- Oops, the code below will still run
      &lt;&amp; /shared/expensive.mhtml &amp;&gt;
   --&gt;
    </pre> </li>
</ul> <h2>WHITESPACE AND NEWLINES</h2> <h3>Newlines between blocks</h3>
<p>Mason will ignore a single newline between blocks, so that you can space them nicely. Additional newlines beyond that will be displayed.</p>

<pre>   &lt;%class&gt;
   ...
   &lt;/%class&gt;
                     &lt;-- ignored
   &lt;%method foo&gt;
   ...
   &lt;/%method&gt;
                     &lt;-- ignored
                     &lt;-- displayed
   &lt;%method bar&gt;
   ...
   &lt;/%method&gt;
</pre> <h3>Backslash at end of line</h3>
<p>A backslash (\) at the end of a line suppresses the newline. In HTML components, this is mostly useful for fixed width areas like &quot;&lt;pre&gt;&quot; tags, since browsers ignore white space for the most part. An example:</p>

<pre>    &lt;pre&gt;
    foo
    % if (1) {
    bar
    % }
    baz
    &lt;/pre&gt;
</pre>
<p>outputs</p>

<pre>    foo
    bar
    baz
</pre>
<p>because of the newlines on lines 2 and 4. (Lines 3 and 5 do not generate a newline because the entire line is taken by Perl.) To suppress the newlines:</p>

<pre>    &lt;pre&gt;
    foo\
    % if (1) {
    bar\
    % }
    baz
    &lt;/pre&gt;
</pre>
<p>which prints</p>

<pre>    foobarbaz
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
