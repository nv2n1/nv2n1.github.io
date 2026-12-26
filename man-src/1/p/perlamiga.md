---

title: "perlamiga(1)"
name: "perlamiga"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlamiga/"
description: "perlamiga – Perl under AmigaOS 4.1"
---

<p>perlamiga – Perl under AmigaOS 4.1</p> <h2>NOTE</h2>
<p>This is a port of Perl 5.22.1, it is a fresh port and not in any way compatible with my previous ports of Perl 5.8 and 5.16.3. This means you will need to reinstall / rebuild any third party modules you have installed.</p>
<p>newlib.library version 53.28 or greater is required.</p> <h2>SYNOPSIS</h2>
<p>Once perl is installed you can read this document in the following way</p><pre><code>        sh -c "perldoc perlamiga"</code></pre><p>or you may read as is: either as README.amiga, or pod/perlamiga.pod.</p><h2>DESCRIPTION</h2> <h3>Prerequisites for running Perl 5.22.1 under AmigaOS 4.1</h3>
<dl> 
<dt><b>AmigaOS 4.1 update 6 with all updates applied as of 9th October 2013</b></dt> 
<dd>The most important of which is:</dd> 
<dt><b>newlib.library version 53.28 or greater</b></dt> 
 
<dt><b>AmigaOS SDK</b></dt> 
<dd>Perl installs into the SDK directory structure and expects many of the build tools present in the SDK to be available. So for the best results install the SDK first.</dd> 
<dt><b>abc-shell</b></dt> 
<dd>If you do not have the SDK installed you must at least have abc-shell installed or some other suitable sh port. This is required to run external commands and should be available as 'sh' in your path.</dd>
</dl> <h3>Starting Perl programs under AmigaOS 4.1</h3>
<p>Perl may be run from the AmigaOS shell but for best results should be run under abc-shell. (abc-shell handles file globbing, pattern expansion, and sets up environment variables in the UN*Xy way that Perl expects.)</p>
<p>For example:</p>

<pre>        New Shell process 10
        10.AmigaOS4:&gt; sh
        /AmigaOS4&gt;perl path:to/myprog arg1 arrg2 arg3
</pre>
<p>Abc-shell can also launch programs via the #! syntax at the start of the program file, it's best use the form #!SDK:Local/C/perl so that the AmigaOS shell may also find perl in the same way. AmigaOS requires the script bit to be set for this to work</p>

<pre>        10.AmigaOS4:&gt; sh
        /AmigaOS4&gt;myprog arg1 arrg2 arg3
</pre> <h3>Limitations of Perl under AmigaOS 4.1</h3>
<dl> 
<dt><b>Nested Piped programs can crash when run from older abc-shells</b></dt> 
<dd>abc-shell version 53.2 has a bug that can cause crashes in the subprocesses used to run piped programs, if a later version is available you should install it instead.</dd> 
<dt><b>Incorrect or unexpected command line unescaping</b></dt> 
<dd>newlib.library 53.30 and earlier incorrectly unescape slashed escape sequences e.g. \&quot; \n \t etc requiring unusual extra escaping.</dd> 
<dt><b>Starting subprocesses via open has limitations</b></dt> 
<dd> <pre>        open FH, &quot;command |&quot;
    </pre> <p>Subprocesses started with open use a minimal <b>popen()</b> routine and therefore they do not return pids usable with waitpid etc.</p> </dd> 
<dt>If you find any other limitations or bugs then let me know.</dt> 
<dd>Please report bugs in this version of perl to andy@broad.ology.org.uk in the first instance.</dd>
</dl> <h2>INSTALLATION</h2>
<p>This guide assumes you have obtained a prebuilt archive from os4depot.net.</p>
<p>Unpack the main archive to a temporary location (RAM: is fine).</p>
<p>Execute the provided install script from shell or via its icon.</p>
<p>You <b>must not</b> attempt to install by hand.</p>
<p>Once installed you may delete the temporary archive.</p>
<p>This approach will preserve links in the installation without creating duplicate binaries.</p>
<p>If you have the earlier ports perl 5.16 or 5.8 installed you may like to rename your perl executable to perl516 or perl58 or something similar before the installation of 5.22.1, this will allow you to use both versions at the same time.</p> <h2>Amiga Specific Modules</h2> <h3>Amiga::ARexx</h3>
<p>The Amiga::ARexx module allows you to easily create a perl based ARexx host or to send ARexx commands to other programs.</p>
<p>Try &quot;perldoc Amiga::ARexx&quot; for more info.</p> <h3>Amiga::Exec</h3>
<p>The Amiga::Exec module introduces support for <b>Wait()</b>.</p>
<p>Try &quot;perldoc Amiga::Exec&quot; for more info.</p> <h2>BUILDING</h2>
<p>To build perl under AmigaOS from the patched sources you will need to have a recent version of the SDK. Version 53.29 is recommended, earlier versions will probably work too.</p>
<p>With the help of Jarkko Hietaniemi the Configure system has been tweaked to run under abc-shell so the recommend build process is as follows.</p>

<pre>        stack 2000000
        sh Configure -de
        gmake
</pre>
<p>This will build the default setup that installs under SDK:local/newlib/lib/</p> <h2>CHANGES</h2>
<dl> 
<dt><b>August 2015</b></dt> 

</dl> <dl> 
<dt>Port to Perl 5.22</dt> 
 
<dt>Add handling of NIL: to <b>afstat()</b></dt> 
 
<dt>Fix inheritance of environment variables by subprocesses.</dt> 
 
<dt>Fix exec, and exit in &quot;forked&quot; subprocesses.</dt> 
 
<dt>Fix issue with newlib's unlink, which could cause infinite loops.</dt> 
 
<dt>Add <b>flock()</b> emulation using IDOS-&gt;LockRecord thanks to Tony Cook for the suggestion.</dt> 
 
<dt>Fix issue where kill was using the wrong kind of process ID</dt> 

</dl> 
<dl> 
<dt><b>27th November 2013</b></dt> 

</dl> <dl> 
<dt>Create new installation system based on installperl links and Amiga protection bits now set correctly.</dt> 
 
<dt>Pod now defaults to text.</dt> 
 
<dt>File::Spec should now recognise an Amiga style absolute path as well as an Unix style one. Relative paths must always be Unix style.</dt> 

</dl> 
<dl> 
<dt><b>20th November 2013</b></dt> 

</dl> <dl> 
<dt>Configured to use SDK:Local/C/perl to start standard scripts</dt> 
 
<dt>Added Amiga::Exec module with support for <b>Wait()</b> and AmigaOS signal numbers.</dt> 

</dl> 
<dl> 
<dt><b>10th October 13</b></dt> 
<dd>First release of port to 5.16.3.</dd>
</dl> <h2>SEE ALSO</h2>
<p>You like this port? See &lt;http://www.broad.ology.org.uk/amiga/&gt; for how you can help.</p>
