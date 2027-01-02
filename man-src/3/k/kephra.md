---
title: "Kephra(3)"
name: "kephra"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kephra/"
description: "Kephra – crossplatform GUI-Texteditor along Perl alike Paradigms"
---

<p>Kephra – crossplatform GUI-Texteditor along Perl alike Paradigms</p> <h2>SYNOPSIS</h2>
<pre><code>        &gt; kephra [&lt;files&gt;]   # start with files already open</code></pre><h2>DESCRIPTION</h2>
<p>This module install's a complete editor application with all its configs and documentation for your programming, web and text authoring.</p> <h3>Philosophy</h3>
<dl> 
<dt>Main Goals</dt> 
<dd>A visually harmonic and beautiful, sparing and elegantly programed Editor, that helpes you with all your daily tasks. It should be also able to operate in the way you prefer and be not afraid to try new things.</dd> 
<dt>In Depth</dt> 
<dd>I know, I know, there are plenty text editors out there, even some really mighty IDE, but still no perfect solution for many programmers. So lets learn from Perl what it takes to build a tool that's powerful and fun to play with for hours and months.</dd>
</dl> <ul> <li>make a low entry barrier (usable like notepad)</li> <li>copy what people like and are used to and whats not inherently broken</li> <li>give choices (TimTowtdi)</li>
</ul> <ul> <li>(e.g. deliver vi and emacs input style)</li> <li>usable with menu, contextmenu, bars, mouse combo, key combos, commands ...</li> <li>configure via dialog and yaml/conf files ...</li>
</ul> 
<ul> <li>highly configurable / adaptable to personal preferences</li> <li>beauty / good integration on GUI, code and config level</li> <li>solve things with minimal effort (no bloat / minimal dependencies)</li> <li>still everything extendable by easy to write plugins</li>
</ul> 
<pre>    I believe strongly that there is much more possible with GUI editors
    and text editors in general than we are used today. So I try to weave
    fresh ideas wherever I can and design Kephra in a way, that every 
    programmer can alter and extend it easily. That can speed up progress
    or at least makes Kephra more comfortable for you.
    That is the plan, but we are currently not nearly that far.
</pre> <dl> 
<dt>Name</dt> 
<dd>Especially from the last item derives the name, which is old egyptian and means something like heart. Because true beauty and a harmonic synchronisation of all parts of the consciousness begins when your heart awakens. Some call that true love. In egypt tradition this was symbolized with a rising sun (ra) and the principle of this was pictured as a scarab beatle with wings. That's also a nice metaphor for an editor through which we give birth to programs, before they rise on their own.</dd> 
<dt>Details</dt> 
<dd>I believe that Kephra's agenda is very similar to Perl's. Its common wisdom that freedom means not only happiness but also life works most effective in freedom. So there should not only be more than one way to write a program, but also more than one way use an editor. You could:</dd>
</dl> <ul> <li>select menu items</li> <li>make kombinations of keystrokes</li> <li>point and click your way with the mouse</li> <li>type short edit commands</li>
</ul> 
<p>So the question should not be vi or emacs, but how to combine the different strengths (command input field and optional emacs-like keymap possibilities). Perl was also a combination of popular tools and concepts into a single powerful language.</p>
<p>Though I don't want to just adopt what has proven to be mighty. There are a lot of tools (especially in the graphical realm) that are still waiting to be discovered or aren't widely known. In Perl we write and rewrite them faster and much more dense than in C or Java. Some function that help me every day a lot, I written were in very few lines.</p>
<p>But many good tools are already on CPAN and Kephra should just be the glue and graphical layer to give you the possibilities of these module to your fingertips in that form you prefer. This helpes also to improve these modules, when they have more users that can give the authors feedback. It motivates the community, when we can use our own tools and the perl ecosystem does not depend on outer software like eclipse, even if it's sometimes useful.</p>
<p>Perl's second slogan is &quot;Keep easy things easy and make hard things possible&quot;. To me it reads &quot;Don't scare away the beginners and grow as you go&quot;. And like Perl I want to handle the complex things with as least effort as possible. From the beginning Kephra was a useful program and will continue so.</p> <h3>Features</h3>
<p>Beside all the basic stuff that you would expect I listed here some features by category in main menu:</p>
<dl> 
<dt>File</dt> 
<dd>file sessions, history, simple templates, open all of a dir, insert, autosave by timer, save copy as, rename, close all other, detection if file where changed elsewhere</dd> 
<dt>Editing</dt> 
<dd>unlimited undo with fast modes, replace (clipboard and selection), line edit functions, move line/selection, indenting, block formatting, delete trailing space, comment, convert (case, space or indention) rectangular selection with mouse and keyboard, auto- and braceindention</dd> 
<dt>Navigation</dt> 
<dd>bracenav, blocknav, doc spanning bookmarks, goto last edit, last doc, rich search, incremental search, searchbar and search dialog</dd> 
<dt>Tools</dt> 
<dd>run script (integrated output panel), notepad panel, color picker</dd> 
<dt>Doc Property</dt> 
<dd>syntax mode, codepage, tab use, tab width, EOL, write protection</dd> 
<dt>View</dt> 
<dd>all app parts and margins can be switched on and off, syntaxhighlighting bracelight, ight margin, indention guide, caret line, line wrap, EOL marker, visible whitespace, changeable font</dd> 
<dt>Configs</dt> 
<dd>config files to be opened through a menu: settings, all menus, commandID's, event binding, icon binding, key binding, localisation (translate just one file to transelate the app), syntaxmodes <p>and some help texts to be opened as normal files</p> </dd>
</dl> <h2>ROADMAP</h2> <h3>Overview</h3>
<p>Enduser Release 0.1</p>

<pre>    a very simple editor
</pre>
<p>Enduser Release 0.2</p>

<pre>    multiple documents, file session
</pre>
<p>Enduser Release 0.3</p>

<pre>    searchbar and more comfort
</pre>
<p>Enduser Release 0.4</p>

<pre>    This release was about getting the editor liquid or highly configurable.
    Its also about improvements in the user interface and of course the little
    things we missed. It also contains interpreter output panel and a notepad.
</pre>
<p>Enduser Release 0.5</p>

<pre>    This release is about getting Kephra into the 'real' world out there
    and adding feature that are most needed and removing most hindering barriers.
    Folding, encodings, printing, .... and lot of minor tools and more help.
</pre>
<p>Enduser Release 0.6</p>

<pre>    This release will be about extending Kephra internal extensions like a 
    file brwoser, command line and tree lib as Plugin API.
</pre>
<p>Enduser Release 0.7</p>

<pre>     Introducing Syntaxmodes, for language sensitive data and functionions.
</pre>
<p>Enduser Release 0.8</p>

<pre>    more heavier stuff like debugger
</pre> <h3>This Cycle</h3>
<dl> 
<dt>Testing 0.4.1 - code folding</dt> 
 
<dt>Testing 0.4.2 - folding and GUI refined, movable tabs, 2 more tools, doc data</dt> 
 
<dt>Testing 0.4.3 - utf, marker, folding finished, 3 more tools, help links</dt> 
 
<dt>Testing 0.4.4 - new mouse control, 2 more tools, updated docs</dt> 
 
<dt>Testing 0.4.5 - more encodings, local notepad</dt> 
 
<dt>Testing 0.4.6 - config dialog</dt> 
 
<dt>Stable 0.5 - about dialog</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Kephra&gt;</p>
<p>For other issues, contact the author.</p>
<p>More info and resources you find on our sourceforge web page under:</p>
<p>&lt;http://kephra.sourceforge.net&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<ul> <li>Herbert Breunung &lt;lichtkind@cpan.org&gt; (main author)</li> <li>Jens Neuwerk (author of icons, GUI advisor)</li> <li>Andreas Kaschner (linux and mac ports)</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt; (cpanification)</li> <li>Renee Bäcker &lt;module@renee-baecker.de&gt; (color picker)</li> <li>Fabrizio Regalli &lt;fabreg@fabreg.it&lt;gt&gt; (typos)</li> <li>many more since we study other editors a lot and also the padre sources</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This Copyright applies only to the &quot;Kephra&quot; Perl software distribution, not the icons bundled within.</p>
<p>Copyright 2004 - 2010 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU GPL.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
