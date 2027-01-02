---
title: "Tickit::App::Plugin::EscapePrefix(3)"
name: "tickit-app-plugin-escapeprefix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-app-plugin-escapeprefix/"
description: "\"Tickit::App::Plugin::EscapePrefix\" – \"Tickit\" application plugin for Escape-prefixed shortcut keys"
---

<p>&quot;Tickit::App::Plugin::EscapePrefix&quot; – &quot;Tickit&quot; application plugin for Escape-prefixed shortcut keys</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::App::Plugin::EscapePrefix;
   my $tickit = Tickit-&gt;new;
   Tickit::App::Plugin::EscapePrefix-&gt;apply( $tickit );
   ...
   $tickit-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This package applies code to a Tickit instance to let it handle &quot;&lt;Escape &gt;&quot;-prefixed shortcut keys, by converting them into the equivalent &quot;&lt;M-...&gt;&quot; modified keys instead.</p>
<p>Once applied using the &quot;apply&quot; method, the plugin will consume any plain &quot;&lt;Escape&gt;&quot; keys typed at the terminal. If another key arrives soon afterwards, this key will be consumed and instead a new keypress event emitted that adds the &quot;meta&quot; modifier to it. For example, typing &quot;&lt;Escape&gt; &lt;a&gt;&quot; will instead emit the modified key &quot;&lt;M-a&gt;&quot; to the application. If no subsequent key arrives after a timeout of 3 seconds then the modification will not apply.</p>
<p>While the plugin is still pending anothey keypress to modify, a small indicator window will appear in the bottom left of the display, showing &quot;ESC-&quot; in a reverse-video style, to remind the user the keypress is pending.</p> <h2>METHODS</h2> <h3>apply</h3>
<pre>   Tickit::App::Plugin::EscapePrefix-&gt;apply( $tickit )
</pre>
<p>Applies the plugin code to the given toplevel Tickit instance.</p> <h2>TODO</h2>
<p>Much configuration - timeout; style, text and position of indicator window</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
