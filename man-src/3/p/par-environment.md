---
title: "PAR::Environment(3)"
name: "par-environment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-environment/"
description: "PAR::Environment – Index and reference of PAR environment variables"
---

<p>PAR::Environment – Index and reference of PAR environment variables</p> <h2>DESCRIPTION</h2>
<p>PAR uses various environment variables both during the building process of executables or PAR archives and the <i>use</i> of them. Since the wealth of combinations and settings might confuse one or the other (like me), this document is intended to document all environment variables which PAR uses.</p>
<p>Wherever I want to refer to the $ENV{FOO} environment hash entry, I will usually talk about the &quot;FOO&quot; variable for brevity.</p> <h2>INDEX OF ENVIRONMENT VARIABLES</h2>
<p><b>Please note that this is still very, very incomplete! Contributions welcome!</b></p>
<p>For each variable, there should be a description what it contains, when it can be expected to exist (and contain meaningful information), when it is sensible to define it yourself, and what effect this has.</p>
<p>Of course, the description may use examples.</p> <h3>PAR_0</h3>
<p>If the running program is run from within a PAR archive or pp-produced executable, this variable contains the name of the extracted program (i.e. .pl file). This is useful of you want to open the source code file of the running program.</p>
<p>For example, if you package a file <i>foo.pl</i> into <i>bar.par</i> and run <i>foo.pl</i> with this command</p>

<pre>  par.pl foo.par bar.pl
</pre>
<p>then the &quot;PAR_0&quot; variable will contain something like &quot;/tmp/par-youser/cache-b175f53eb731da9594e0dde337d66013ddf25a44/495829f0.pl&quot; where &quot;youser&quot; is your username and &quot;/tmp/par-youser/cache-b175f53eb731da9594e0dde337d66013ddf25a44/&quot; is the PAR cache directory (&quot;PAR_TEMP&quot;).</p>
<p>The name of the PAR cache directory can take a number of different forms, so use &quot;PAR_0&quot; if you want to find the extracted program's .pl file -- attempting to construct the name yourself requires complex logic that has already produced the value in &quot;PAR_0&quot;.</p>
<p>This works the same for executable binaries (<i>.exe</i>, ...).</p>
<p>If you are looking for the name and path of the pp-ed binary file, please refer to the &quot;PAR_PROGNAME&quot; variable.</p> <h3>PAR_CLEAN</h3>
<p>Users should set &quot;PAR_GLOBAL_CLEAN&quot; instead.</p>
<p>Recreated from &quot;PAR_GLOBAL_CLEAN&quot; and the value of &quot;-C&quot; from the YAML file by the PAR loader, and used within loader to control the initial behavior of extraction, and the final behavior of cleanup. The user can reference &quot;PAR_CLEAN&quot; in the application to determine which of these behaviors is being used for this run of the application.</p> <h3>PAR_DEBUG</h3>
<p>Users should set &quot;PAR_GLOBAL_DEBUG&quot; instead.</p>
<p>If this variable is set to a true value and <i>par.pl</i> is run, verbose output is sent to STDOUT or the logging filehandle. This is overridden by the &quot;-q&quot; option to <i>par.pl</i>, for steps after argument parsing occurs.</p>
<p>This currently only influences <i>par.pl</i>. Whether this is the intended behaviour remains to be verified.</p> <h3>PAR_GLOBAL_CLEAN</h3>
<p>Setting &quot;PAR_GLOBAL_CLEAN&quot; alters the behavior of par applications which see that environment variable at launch. &quot;PAR_GLOBAL_CLEAN&quot; overrides the &quot;-C&quot; option. Settings of 0 and 1 are supported. 0 corresponds to not using &quot;-C&quot; on the pp command line; 1 corresponds to using &quot;-C&quot; on the pp command line. &quot;PAR_GLOBAL_CLEAN&quot; is ignored if &quot;PAR_GLOBAL_TEMP&quot; is set, yet it controls the form of &quot;PAR_TEMP&quot; when &quot;PAR_GLOBAL_TEMP&quot; is not set.</p> <h3>PAR_GLOBAL_DEBUG</h3>
<p>The PAR loader becomes more verbose when &quot;PAR_DEBUG&quot; is set. Setting &quot;PAR_GLOBAL_DEBUG&quot; guarantees that &quot;PAR_DEBUG&quot; will be set internally, initially. See &quot;PAR_DEBUG&quot; for more details.</p> <h3>PAR_GLOBAL_TEMP</h3>
<p>Contributes to the calculation of &quot;PAR_TEMP&quot;, and is further explained there.</p> <h3>PAR_GLOBAL_TMPDIR</h3>
<p>Contributes to the calculation of &quot;PAR_TEMP&quot;, and is further explained there.</p> <h3>PAR_INITIALIZED</h3>
<p>This environment variable is for internal use by the PAR binary loader only. Documented only to avoid surprises if spawned applications expect to see a value initialized by the user.</p> <h3>PAR_PROGNAME</h3>
<p>&quot;PAR_PROGNAME&quot; is set to the fully-qualified path name of the executable program. On Windows, this is reliably obtained from the &quot;GetModuleFileName&quot; API. On other OSes, if the C runtime is given a qualified path name, it is used, or the unqualified file name given is qualified by walking the path. This is reasonably reliable given normal program spawning conventions, but cannot be guaranteed to be correct in all circumstances.</p> <h3>PAR_APP_REUSE</h3>
<p>Strictly internal. Skip this section if you're not a PAR developer.</p>
<p>The variable shouldn't ever be exposed to user code and packaged applications should not depend on it being set or not.</p>
<p>If an application has been packaged with the &quot;--reusable&quot; option, the bootstrapping code will set this environment variable to the name of the program that is to be run instead of the packaged program. The <i>main.pl</i> loader script fetches the file name, deletes the environment variable, and then runs the given program.</p> <h3>PAR_RUN</h3>
<p>This environment variable was set during constructions of &quot;PAR::Packer&quot; objects (usually during <i>pp</i> runs only) by versions of PAR up to 0.957. Since PAR 0.958, this variable is unused.</p> <h3>PAR_SPAWNED</h3>
<p>This variable is used internally by the <i>parl</i> binary loader to signal the child process that it's the child.</p>
<p>You should not rely on this variable outside of the PAR binary loader code. For a slightly more detailed discussion, please refer to the <i>who_am_i.txt</i> documentation file in the PAR source distribution which was contributed by Alan Stewart.</p>
<p>Documented only to avoid surprises if spawned applications expect to see a value initialized by the user.</p> <h3>PAR_TEMP</h3>
<p>Users should set &quot;PAR_GLOBAL_TEMP&quot; instead. &quot;PAR_TEMP&quot; is calculated from a variety of other variables. See the &quot;NOTES&quot; section in the pod for PAR.pm for a complete description of how the calculation proceeds. &quot;PAR_TEMP&quot;, once calculated, is used as the location where PAR stores its extracted, temporary file cache.</p> <h3>PAR_TMPDIR</h3>
<p>Contributes to the calculation of &quot;PAR_TEMP&quot;, and is further explained there. Users should set &quot;PAR_GLOBAL_TMPDIR&quot; instead.</p> <h3>PAR_VERBATIM</h3>
<p>The &quot;PAR_VERBATIM&quot; variable controls the way Perl code is packaged into a PAR archive or binary executable. If it is set to a true value during the packaging process, modules (and scripts) are <b>not</b> passed through the default &quot;PAR::Filter::PodStrip&quot; filter which removes all POD documentation from the code. Note that the &quot;PAR::Filter::PatchContent&quot; filter is still applied.</p>
<p>The &quot;-F&quot; option to the <i>pp</i> tool overrides the &quot;PAR_VERBATIM&quot; setting. That means if you set &quot;PAR_VERBATIM=1&quot; but specify &quot;-F PodStrip&quot; on the &quot;pp&quot; command line, the &quot;PodStrip&quot; filter will be applied.</p>
<p>&quot;PAR_VERBATIM&quot; is not used by the PAR application.</p> <h3>PAR_VERBOSE</h3>
<p>Setting this environment variable to a positive integer has the same effect as using the &quot;-verbose&quot; switch to <i>pp</i>.</p> <h3>PP_OPTS</h3>
<p>During a <i>pp</i> run, the contents of the &quot;PP_OPTS&quot; variable are treated as if they were part of the command line. In newer versions of PAR, you can also write options to a file and execute <i>pp</i> as follows to read the options from the file:</p>

<pre>  pp @FILENAME
</pre>
<p>That can, of course, be combined with other command line arguments to <i>pp</i> or the &quot;PP_OPTS&quot; variable.</p> <h3>TMP, TEMP, TMPDIR, TEMPDIR</h3>
<p>Please refer to &quot;PAR_TMPDIR&quot;.</p> <h2>SEE ALSO</h2>
<p>PAR, PAR::Tutorial</p>
<p>par.pl, parl, pp</p>
<p>PAR::Dist for details on PAR distributions.</p> <h2>AUTHORS</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR/issues&gt;. If you need support, however, joining the &lt;par@perl.org&gt; mailing list is preferred.</p> <h2>COPYRIGHT</h2>
<p>PAR: Copyright 2003-2010 by Audrey Tang, &lt;cpan@audreyt.org&gt;.</p>
<p>This document: Copyright 2006-2010 by Steffen Mueller, &lt;smueller@cpan.org&gt;</p>
<p>Some information has been taken from Alan Stewart's extra documentation in the <i>contrib/</i> folder of the PAR distribution.</p>
<p>This program or documentation is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
