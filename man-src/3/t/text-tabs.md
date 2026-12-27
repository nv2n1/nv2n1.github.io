---
title: "Text::Tabs(3)"
name: "text-tabs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-tabs/"
description: "Text::Tabs – expand and unexpand tabs like unix expand(1) and unexpand(1)"
---

<p>Text::Tabs – expand and unexpand tabs like unix <a href="/docs/linux/man/1-expand/">expand</a>(1) and <a href="/docs/linux/man/1-unexpand/">unexpand</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Tabs;
  $tabstop = 4;  # default = 8
  @lines_without_tabs = expand(@lines_with_tabs);
  @lines_with_tabs = unexpand(@lines_without_tabs);</code></pre><h2>DESCRIPTION</h2>
<p>Text::Tabs does most of what the unix utilities <b><a href="/docs/linux/man/1-expand/">expand</a></b>(1) and <b><a href="/docs/linux/man/1-unexpand/">unexpand</a></b>(1) do. Given a line with tabs in it, &quot;expand&quot; replaces those tabs with the appropriate number of spaces. Given a line with or without tabs in it, &quot;unexpand&quot; adds tabs when it can save bytes by doing so, like the &quot;unexpand -a&quot; command.</p>
<p>Unlike the old unix utilities, this module correctly accounts for any Unicode combining characters (such as diacriticals) that may occur in each line for both expansion and unexpansion. These are overstrike characters that do not increment the logical position. Make sure you have the appropriate Unicode settings enabled.</p> <h2>EXPORTS</h2>
<p>The following are exported:</p>
<dl> 
<dt>expand</dt> 
 
<dt>unexpand</dt> 
 
<dt>$tabstop</dt> 
<dd>The $tabstop variable controls how many column positions apart each tabstop is. The default is 8. <p>Please note that local($tabstop) doesn't do the right thing and if you want to use &quot;local&quot; to override $tabstop, you need to use local($Text::Tabs::tabstop).</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre>  #!perl
  # unexpand -a
  use Text::Tabs;
  while (&lt;&gt;) {
    print unexpand $_;
  }
</pre>
<p>Instead of the shell's &quot;expand&quot; command, use:</p>

<pre>  perl -MText::Tabs -n -e 'print expand $_'
</pre>
<p>Instead of the shell's &quot;unexpand -a&quot; command, use:</p>

<pre>  perl -MText::Tabs -n -e 'print unexpand $_'
</pre> <h2>BUGS</h2>
<p>Text::Tabs handles only tabs (&quot;\t&quot;) and combining characters (&quot;/\pM/&quot;). It doesn't count backwards for backspaces (&quot;\t&quot;), omit other non-printing control characters (&quot;/\pC/&quot;), or otherwise deal with any other zero-, half-, and full-width characters.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1996-2002,2005,2006 David Muir Sharnoff. Copyright (C) 2005 Aristotle Pagaltzis Copyright (C) 2012-2013 Google, Inc. This module may be modified, used, copied, and redistributed at your own risk. Although allowed by the preceding license, please do not publicly redistribute modified versions of this code with the name &quot;Text::Tabs&quot; unless it passes the unmodified Text::Tabs test suite.</p>
