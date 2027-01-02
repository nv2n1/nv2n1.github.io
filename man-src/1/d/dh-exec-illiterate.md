---
title: "dh-exec-illiterate(1)"
name: "dh-exec-illiterate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-exec-illiterate/"
description: "dh-exec-illiterate – Write literate debhelper config files!"
---

<p>dh-exec-illiterate – Write literate debhelper config files!</p> <h2>SYNOPSIS</h2>
<pre><code>#! /usr/bin/dh-exec --with=illiterate,subst,install
Greetings, my dear reader, and welcome to the awesome world of
literate programming!
Today, we're going to explore how to write a debhelper install file in
a literate manner. Trust me, it's going to be lots and lots of fun!
So, what exactly are we trying to accomplish? We're going to try
installing a file from `src/this-file' in the source tree, to a
multi-arched path in the binary file. Lets say, to
`/usr/lib/foo/${DEB_HOST_MULTIARCH}/'.
Of course, ${DEB_HOST_MULTIARCH} is a variable, and will be expanded
later in the dh-exec pipeline. It'll be something like
x86_64-linux-gnu.
Furthermore, we want to install all files from the 'usr/lib' directory
under debian/tmp. If we were writing an illiteral install file, we'd
write this rule as:
    usr/lib
But the above description is much easier to understand, isn't it?
We're almost finished! One thing left to do, is to install a script
named `rename-me', to `/usr/share/foo/new-name' - we renamed it
in the process!</code></pre><h2>DESCRIPTION</h2>
<p>The dh-exec-illiterate sub-command, unlike the others, does not serve any particular case, except to serve as a warning to all, that things can be taken to an extreme, even with dh-exec. On the other hand, it is just like the other sub-commands in that it must not be called directly, but through <i>dh-exec</i>(1), which automatically runs all available sub-commands if run bare; or explicitly with <b>dh-exec --with=illiterate</b>.</p>
<p>It is a program that will translate its input from pretty much free-form text into something that resembles an install file. At least, that's the only supported output format for now.</p>
<p>Everything that's not recognised, will be ignored, and not printed. The recognised constructs are:</p>

<dl> 
<dt><b>`source'</b> <i>...</i> <b>`destination'</b></dt> 
<dd>The first string between a backtick and a single quote will be treated as the source file, the next such string will be the destination. If the destination ends with a slash, dh-exec-illiterate will consider it a directory, otherwise it will output a construct that dh-exec-install can recognise as a rename operation.  </dd> 
<dt><b>'source'</b></dt> 
<dd>A string, without whitespace, between two single quotes is treated as a source, whose destination is unspecified, and is left up to <i><a href="/docs/linux/man/1-dh_install/">dh_install</a></i>(1) to figure out.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>DH_EXEC_SCRIPTDIR</i></p>
<p>Indicates which directory the command-specific scripts should be sought for. If not specified, scripts will be searched for in <i>/usr/share/dh-exec/</i>.</p>
 <h2>FILES</h2>
<p><i>$DH_EXEC_SCRIPTDIR/dh-exec-illiterate-*</i></p>
<p>The various scripts for the higher-level program.</p>
 <h2>VERSIONS</h2>
<p>The sub-command was introduced in dh-exec version <i>0.1</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>dh-exec</b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
