---
title: "Template::Alloy::Stream(3)"
name: "template-alloy-stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-stream/"
description: "Template::Alloy::Stream – Stream role - allows for playing out the AST and printing straight to file handle"
---

<p>Template::Alloy::Stream – Stream role - allows for playing out the AST and printing straight to file handle</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::Stream role works similar to the PLAY role, but instead of accumulating the data, it prints it as soon as it is available.</p>
<p>All directives are supported except for the CLEAR directive which is meaningless.</p>
<p>Most configuration items are supported - except for the TRIM directive which cannot be used because the output is not buffered into a variable that can be trimmed.</p>
<p>The WRAPPER directive is still supported - but it essentially turns off STREAM as the content must be generated before playing the WRAPPER templates.</p> <h2>ROLE METHODS</h2>
<dl> 
<dt>&quot;stream_tree&quot;</dt> 
<dd>Similar to play_tree from the Play role, but prints output to the screen as soon as it is ready.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
