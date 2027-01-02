---
title: "Log::Agent::Tag_List(3)"
name: "log-agent-tag_list"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-tag_list/"
description: "Log::Agent::Tag_List – user-defined tags to add to every log"
---

<p>Log::Agent::Tag_List – user-defined tags to add to every log</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent qw(logtags);
 my $taglist = logtags();
 $taglist-&gt;append(@tags);        # adds @tags at the tail of list
 $taglist-&gt;prepend(@tags);       # adds @tags at the head of list</code></pre><h2>DESCRIPTION</h2>
<p>This class handles the list of user-defined tags, which are added to each log message. The initial list is taken from the &quot;-tags&quot; argument of the <b>logconfig()</b> routine. See <b>Log::Agent</b>(3).</p> <h2>INTERFACE</h2>
<p>The following interface is available:</p>
<dl> 
<dt>append <i>list</i></dt> 
<dd>Append <i>list</i> of &quot;Log::Agent::Tag&quot; objects to the existing list.</dd> 
<dt>prepend <i>list</i></dt> 
<dd>Prepends <i>list</i> of &quot;Log::Agent::Tag&quot; objects to the existing list.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3), <b>Log::Agent::Tag</b>(3).</p>
