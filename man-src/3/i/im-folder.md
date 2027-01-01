---
title: "IM::Folder(3)"
name: "im-folder"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-folder/"
description: "IM::Folder – mail/news folder handler"
---

<p>IM::Folder – mail/news folder handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Folder;
 $current_folder_name = &amp;cur_folder();
 &amp;set_cur_folder($new_current_folder_name);
 ($number_of_files,
  $number_of_message_files,
  $minimum_message_number,
  $maximum_message_number) = &amp;folder_info($folder_name);
 $message_number = &amp;message_number($message_number_or_name);
 @message_number_array = &amp;message_range($message_range_string);
 $message_file_path = &amp;message_name($folder_name, $message_number);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Folder</i> module handles mail/news message folders.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> &amp;cur_folder();
     results &quot;+inbox&quot;
 &amp;set_cur_folder(&quot;+inbox&quot;);
 ($a, $b, $c, $d) = &amp;folder_info(&quot;+inbox&quot;);
     results (10, 3, 1, 3)
 &amp;message_number(&quot;+inbox&quot;, &quot;cur&quot;);
     results 3
 &amp;message_range(&quot;+inbox&quot;, &quot;1-3&quot;);
     results (1, 2, 3)
 &amp;message_name(&quot;+inbox&quot;, &quot;3&quot;);
     results &quot;/usr/home/itojun/Mail/inbox/3&quot;
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
