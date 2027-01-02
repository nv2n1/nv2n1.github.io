---
title: "Exporter::Easiest(3)"
name: "exporter-easiest"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-easiest/"
description: "Exporter::Easiest – Takes even more drudgery out of Exporting symbols"
---

<p>Exporter::Easiest – Takes even more drudgery out of Exporting symbols</p> <h2>SYNOPSIS</h2>
<p>In module YourModule.pm:</p><pre><code>  package YourModule;
  use Exporter::Easiest q(
    EXPORT =&gt; :tag1
    OK =&gt; munge frobnicate
        :tag1 =&gt; a b c 
        :tag2 =&gt; :tag1 d e f
    FAIL =&gt; f g h
  );</code></pre><p>In other files which wish to use YourModule:</p><pre><code>  use ModuleName qw(frobnicate);      # import listed symbols
  frobnicate ($left, $right)          # calls YourModule::frobnicate</code></pre><h2>DESCRIPTION</h2>
<p>The Exporter::Easiest module is a wrapper around Exporter::Easy. It allows you to pass the arguments into Exporter::Easy without all those tiresome []s and <b>qw()</b>s. You pass arguments in as a string or an array of strings. You no longer need to bracket lists or take references. If want, you can also leave out the TAGS key and just put tag definitions along with the other keys.</p>
<p>The important thing to remember is that tags should be preceded by ':' everywhere, including to the left of the '=&gt;', otherwise it'll get confused. And don't worry I haven't done something horribly pythonesque, whitespace is not significant, all the parsing logic revolves around the use of ':'s and '=&gt;'s</p> <h2>SEE ALSO</h2>
<p>For the real details on exporting symbols see Exporter and Exporter::Easy.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Exporter-Easy&gt;</p> <h2>AUTHOR</h2>
<p>Written by Fergal Daly &lt;fergal@esatclear.ie&gt;.</p> <h2>LICENSE</h2>
<p>Under the same license as Perl itself</p>
