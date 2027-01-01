---
title: "CPANPLUS(3)"
name: "cpanplus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus/"
description: "CPANPLUS – API & CLI access to the CPAN mirrors"
---

<p>CPANPLUS – API &amp; CLI access to the CPAN mirrors</p> <h2>SYNOPSIS</h2>
<pre><code>    ### standard invocation from the command line
    $ cpanp
    $ cpanp -i Some::Module
    $ perl -MCPANPLUS -eshell
    $ perl -MCPANPLUS -e'fetch Some::Module'</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CPANPLUS&quot; library is an API to the &quot;CPAN&quot; mirrors and a collection of interactive shells, commandline programs, etc, that use this API.</p> <h2>GUIDE TO DOCUMENTATION</h2> <h3>GENERAL USAGE</h3>
<p>This is the document you are currently reading. It describes basic usage and background information. Its main purpose is to assist the user who wants to learn how to invoke CPANPLUS and install modules from the commandline and to point you to more indepth reading if required.</p> <h3>API REFERENCE</h3>
<p>The &quot;CPANPLUS&quot; API is meant to let you programmatically interact with the &quot;CPAN&quot; mirrors. The documentation in CPANPLUS::Backend shows you how to create an object capable of interacting with those mirrors, letting you create &amp; retrieve module objects. CPANPLUS::Module shows you how you can use these module objects to perform actions like installing and testing.</p>
<p>The default shell, documented in CPANPLUS::Shell::Default is also scriptable. You can use its API to dispatch calls from your script to the CPANPLUS Shell.</p> <h2>COMMANDLINE TOOLS</h2> <h3>STARTING AN INTERACTIVE SHELL</h3>
<p>You can start an interactive shell by running either of the two following commands:</p>

<pre>    $ cpanp
    $ perl -MCPANPLUS -eshell
</pre>
<p>All commands available are listed in the interactive shells help menu. See &quot;cpanp -h&quot; or CPANPLUS::Shell::Default for instructions on using the default shell.</p> <h3>CHOOSE A SHELL</h3>
<p>By running &quot;cpanp&quot; without arguments, you will start up the shell specified in your config, which defaults to CPANPLUS::Shell::Default. There are more shells available. &quot;CPANPLUS&quot; itself ships with an emulation shell called CPANPLUS::Shell::Classic that looks and feels just like the old &quot;CPAN.pm&quot; shell.</p>
<p>You can start this shell by typing:</p>

<pre>    $ perl -MCPANPLUS -e'shell Classic'
</pre>
<p>Even more shells may be available from &quot;CPAN&quot;.</p>
<p>Note that if you have changed your default shell in your configuration, that shell will be used instead. If for some reason there was an error with your specified shell, you will be given the default shell.</p> <h3>BUILDING PACKAGES</h3>
<p>&quot;cpan2dist&quot; is a commandline tool to convert any distribution from &quot;CPAN&quot; into a package in the format of your choice, like for example &quot;.deb&quot; or &quot;FreeBSD ports&quot;.</p>
<p>See &quot;cpan2dist -h&quot; for details.</p> <h2>FUNCTIONS</h2>
<p>For quick access to common commands, you may use this module, &quot;CPANPLUS&quot; rather than the full programmatic API situated in &quot;CPANPLUS::Backend&quot;. This module offers the following functions:</p> <h3>$bool = install( Module::Name | /A/AU/AUTHOR/Module-Name-1.tgz )</h3>
<p>This function requires the full name of the module, which is case sensitive. The module name can also be provided as a fully qualified file name, beginning with a <i>/</i>, relative to the /authors/id directory on a CPAN mirror.</p>
<p>It will download, extract and install the module.</p> <h3>$where = fetch( Module::Name | /A/AU/AUTHOR/Module-Name-1.tgz )</h3>
<p>Like install, fetch needs the full name of a module or the fully qualified file name, and is case sensitive.</p>
<p>It will download the specified module to the current directory.</p> <h3>$where = get( Module::Name | /A/AU/AUTHOR/Module-Name-1.tgz )</h3>
<p>Get is provided as an alias for fetch for compatibility with CPAN.pm.</p> <h3><b>shell()</b></h3>
<p>Shell starts the default CPAN shell. You can also start the shell by using the &quot;cpanp&quot; command, which will be installed in your perl bin.</p> <h2>FAQ</h2>
<p>For frequently asked questions and answers, please consult the &quot;CPANPLUS::FAQ&quot; manual.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Shell::Default, CPANPLUS::FAQ, CPANPLUS::Backend, CPANPLUS::Module, cpanp, cpan2dist</p> <h2>CONTACT INFORMATION</h2>
<ul> <li>Bug reporting: <i>bug-cpanplus@rt.cpan.org</i></li> <li>Questions &amp; suggestions: <i>bug-cpanplus@rt.cpan.org</i></li>
</ul>
