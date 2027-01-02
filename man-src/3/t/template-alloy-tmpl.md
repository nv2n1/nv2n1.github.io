---
title: "Template::Alloy::Tmpl(3)"
name: "template-alloy-tmpl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-tmpl/"
description: "Template::Alloy::Tmpl – Text::Tmpl role"
---

<p>Template::Alloy::Tmpl – Text::Tmpl role</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::Tmpl role provides the syntax and the interface for Text::Tmpl. It also brings many of the features from the various templating systems.</p>
<p>See the Template::Alloy documentation for configuration and other parameters.</p> <h2>ROLE_METHODS</h2>
<dl> 
<dt>&quot;parse_tree_tmpl&quot;</dt> 
<dd>Called by parse_tree when syntax is set to tmpl. Parses for tags Text::Tmpl style.</dd> 
<dt>&quot;set_delimiters&quot;</dt> 
<dd>Sets the START_TAG and END_TAG to use for parsing.  <pre>    $obj-&gt;set_delimiters('#[', ']#');
    </pre> </dd> 
<dt>&quot;strerror&quot;</dt> 
<dd>Can be used for checking the error when compile fails (or you can use -&gt;error). May be called as function or method (Text::Tmpl only allows as function).</dd> 
<dt>&quot;set_strip&quot;</dt> 
<dd>Determines if trailing whitespace on same line is removed. Default is false.</dd> 
<dt>&quot;set_dir&quot;</dt> 
<dd>Sets the path to look for included templates in.</dd> 
<dt>&quot;set_value&quot;</dt> 
<dd>Sets a single value that will be used during processing of the template.  <pre>    $obj-&gt;set_value(key =&gt; $value);
    </pre> </dd> 
<dt>&quot;set_values&quot;</dt> 
<dd>Sets multiple values for use during processing.  <pre>    $obj-&gt;set_values(\%values);
    </pre> </dd> 
<dt>&quot;parse_string&quot;</dt> 
<dd>Processes the passed string.  <pre>    my $out = $obj-&gt;process_string(&quot;#[echo $foo]#&quot;);
    </pre> </dd> 
<dt>&quot;parse_file&quot;</dt> 
<dd>Processes the passed filename.  <pre>    my $out = $obj-&gt;process_file(&quot;my/file.tmpl&quot;);
    </pre> </dd> 
<dt>&quot;loop_iteration&quot;</dt> 
<dd>Same as the Text::Tmpl method - used for adding iterations to a loop.  <pre>    my $ref = $obj-&gt;loop_iteration('loop1'); # creates iteration 0
    $ref-&gt;set_values($hash);
    </pre> </dd> 
<dt>&quot;fetch_loop_iteration&quot;</dt> 
<dd>Gets a previously created loop iteration.  <pre>    my $ref = $obj-&gt;fetch_loop_iteration('loop1', 0);
    $ref-&gt;set_values($hash);
    </pre> </dd>
</dl> <h2>UNSUPPORTED Text::Tmpl METHODS</h2>
<p>register_simple, register_pair, alias_simple, alias_pair, remove_simple, remove_pair, set_debug, errno</p> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
