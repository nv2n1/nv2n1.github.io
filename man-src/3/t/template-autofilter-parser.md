---
title: "Template::AutoFilter::Parser(3)"
name: "template-autofilter-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-autofilter-parser/"
description: "Template::AutoFilter::Parser – parses TT templates and automatically adds filters to tokens"
---

<p>Template::AutoFilter::Parser – parses TT templates and automatically adds filters to tokens</p> <h2>VERSION</h2>
<p>version 0.143050</p> <h2>DESCRIPTION</h2>
<p>Sub-class of Template::Parser.</p> <h2>METHODS</h2>
<p>See Template::Parser for most of these, documented here are added methods.</p> <h3>new</h3>
<p>Accepts all the standard Template::Parser parameters, plus some extra:</p>
<p><i>AUTO_FILTER</i></p>
<p>Accepts a single string, which defines the name of a filter to be applied to all directives omitted from the skip list. This parameter defaults to 'html'.</p>
<p><i>SKIP_DIRECTIVES</i></p>
<p>Allows customization of which Template::Manual::Directives should be exempt from having auto filters applied. Expects an array ref of strings. Default value is the output from $self-&gt;default_skip_directives.</p> <h3>split_text</h3>
<p>Modifies token processing by adding the filter specified in AUTO_FILTER to all filter-less interpolation tokens.</p> <h3>has_skip_field</h3>
<p>Checks the field list of a token to see if it contains directives that should be excluded from filtering.</p> <h3>default_skip_directives</h3>
<p>Provides a reference to a hash containing the default directives to be excluded. Default value is:</p>

<pre>    CALL SET DEFAULT INCLUDE PROCESS WRAPPER BLOCK IF UNLESS ELSIF ELSE
    END SWITCH CASE FOREACH FOR WHILE FILTER USE MACRO TRY CATCH FINAL
    THROW NEXT LAST RETURN STOP CLEAR META TAGS DEBUG
</pre> <h3>make_skip_directives</h3>
<p>Prebuilds a hash of directives to be skipped while applying auto filters.</p> <h2>AUTHOR</h2>
<p>Christian Walde &lt;walde.christian@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Christian Walde has dedicated the work to the Commons by waiving all of his or her rights to the work worldwide under copyright law and all related or neighboring legal rights he or she had in the work, to the extent allowable by law.</p>
<p>Works under CC0 do not require attribution. When citing the work, you should not imply endorsement by the author.</p>
