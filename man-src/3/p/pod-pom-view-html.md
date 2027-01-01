---
title: "Pod::POM::View::HTML(3)"
name: "pod-pom-view-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pom-view-html/"
description: "Pod::POM::View::HTML – create HTML views of POM objects"
---

<p>Pod::POM::View::HTML – create HTML views of POM objects</p> <h2>DESCRIPTION</h2>
<p>HTML view of a Pod Object Model.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;view($self, $type, $item)&quot;</dt> 
 
<dt>&quot;view_pod($self, $pod)&quot;</dt> 
 
<dt>&quot;view_head1($self, $head1)&quot;</dt> 
 
<dt>&quot;view_head2($self, $head2)&quot;</dt> 
 
<dt>&quot;view_head3($self, $head3)&quot;</dt> 
 
<dt>&quot;view_head4($self, $head4)&quot;</dt> 
 
<dt>&quot;view_over($self, $over)&quot;</dt> 
 
<dt>&quot;view_item($self, $item)&quot;</dt> 
 
<dt>&quot;view_for($self, $for)&quot;</dt> 
 
<dt>&quot;view_begin($self, $begin)&quot;</dt> 
 
<dt>&quot;view_textblock($self, $textblock)&quot;</dt> 
 
<dt>&quot;view_verbatim($self, $verbatim)&quot;</dt> 
 
<dt>&quot;view_meta($self, $meta)&quot;</dt> 
 
<dt>&quot;view_seq_bold($self, $text)&quot;</dt> 
<dd>Returns the text of a &quot;B&lt;&gt;&quot; sequence enclosed in a &quot;&lt;b&lt;&gt;&quot; element.</dd> 
<dt>&quot;view_seq_italic($self, $text)&quot;</dt> 
<dd>Returns the text of a &quot;I&lt;&gt;&quot; sequence enclosed in a &quot;&lt;i&lt;&gt;&quot; element.</dd> 
<dt>&quot;view_seq_code($self, $text)&quot;</dt> 
<dd>Returns the text of a &quot;C&lt;&gt;&quot; sequence enclosed in a &quot;&lt;code&lt;&gt;&quot; element.</dd> 
<dt>&quot;view_seq_file($self, $text)&quot;</dt> 
 
<dt>&quot;view_seq_entity($self, $text)&quot;</dt> 
 
<dt>&quot;view_seq_index($self, $text)&quot;</dt> 
<dd>Returns an empty string. Index sequences are suppressed in HTML view.</dd> 
<dt>&quot;view_seq_link($self, $text)&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@kfs.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2000 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
