---

title: "urxvt-matcher(1)"
name: "urxvt-matcher"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-matcher/"
description: "matcher – match strings in terminal output and change their rendition"
---

<p>matcher – match strings in terminal output and change their rendition</p> <h2>DESCRIPTION</h2>
<p>Uses per-line display filtering (&quot;on_line_update&quot;) to underline text matching a certain pattern and make it clickable. When clicked with the mouse button specified in the &quot;matcher.button&quot; resource (default 2, or middle), the program specified in the &quot;matcher.launcher&quot; resource (default, the &quot;url-launcher&quot; resource, &quot;sensible-browser&quot;) will be started with the matched text as first argument. The default configuration is suitable for matching URLs and launching a web browser, like the former &quot;mark-urls&quot; extension.</p>
<p>The default pattern to match URLs can be overridden with the &quot;matcher.pattern.0&quot; resource, and additional patterns can be specified with numbered patterns, in a manner similar to the &quot;selection&quot; extension. The launcher can also be overridden on a per-pattern basis.</p>
<p>It is possible to activate the most recently seen match or a list of matches from the keyboard. Simply bind a keysym to &quot;matcher:last&quot; or &quot;matcher:list&quot; as seen in the example below.</p>
<p>The &quot;matcher:select&quot; action enables a mode in which it is possible to iterate over the matches using the keyboard and either activate them or copy them to the clipboard. While the mode is active, normal terminal input/output is suspended and the following bindings are recognized:</p>
<dl> 
<dt>&quot;Up&quot;</dt> 
<dd>Search for a match upwards.</dd> 
<dt>&quot;Down&quot;</dt> 
<dd>Search for a match downwards.</dd> 
<dt>&quot;Home&quot;</dt> 
<dd>Jump to the topmost match.</dd> 
<dt>&quot;End&quot;</dt> 
<dd>Jump to the bottommost match.</dd> 
<dt>&quot;Escape&quot;</dt> 
<dd>Leave the mode and return to the point where search was started.</dd> 
<dt>&quot;Enter&quot;</dt> 
<dd>Activate the current match.</dd> 
<dt>&quot;y&quot;</dt> 
<dd>Copy the current match to the clipboard.</dd>
</dl>
<p>It is also possible to cycle through the matches using a key combination bound to the &quot;matcher:select&quot; action.</p>
<p>Example: load and use the matcher extension with defaults.</p>

<pre>    URxvt.perl-ext:           default,matcher
</pre>
<p>Example: use a custom configuration.</p>

<pre>    URxvt.url-launcher:       sensible-browser
    URxvt.keysym.C-Delete:    matcher:last
    URxvt.keysym.M-Delete:    matcher:list
    URxvt.matcher.button:     1
    URxvt.matcher.pattern.1:  \\bwww\\.[\\w-]+\\.[\\w./?&amp;@#-]*[\\w/-]
    URxvt.matcher.pattern.2:  \\B(/\\S+?):(\\d+)(?=:|$)
    URxvt.matcher.launcher.2: gvim +$2 $1
</pre> <h3>Regex encoding/wide character matching</h3>
<p>Urxvt stores all text as unicode, in a special encoding that uses one character/code point per column. For various reasons, the regular expressions are matched directly against this encoding, which means there are a few things you need to keep in mind:</p>
<dl> 
<dt>X resources/command line arguments are locale-encoded</dt> 
<dd>The regexes taken from the command line or resources will be converted from locale encoding to unicode. This can change the number of code points per character.</dd> 
<dt>Wide characters are column-padded with $urxvt::NOCHAR</dt> 
<dd>Wide characters (such as kanji and sometimes tabs) are padded with a special character value ($urxvt::NOCHAR). That means that constructs such as &quot;\w&quot; or &quot;.&quot; will only match part of a character, as $urxvt::NOCHAR is not matched by &quot;\w&quot; and both only match the first &quot;column&quot; of a wide character. <p>That means you have to incorporate $urxvt::NOCHAR into parts of regexes that may match wide characters. For example, to match &quot;\w+&quot; you might want to use &quot;[\w$urxvt::NOCHAR]+&quot; instead, and to match a single character (&quot;.&quot;) you might want to use &quot;.$urxvt::NOCHAR*&quot; instead.</p> </dd>
</dl>
