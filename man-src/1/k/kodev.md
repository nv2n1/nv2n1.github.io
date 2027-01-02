---
title: "kodev(1)"
name: "kodev"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kodev/"
description: "kodev – Kore project management tool"
---

<p>kodev – Kore project management tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>kodev [OPTION] ...</code></pre><h2>DESCRIPTION</h2>
<p>This documentation describes the application management tools for building and running a Kore project. For information regarding the technical interface and C bindings, look to <b>kore(3)</b> where these functions and structures are described. <b>Kore</b> projects may be managed using the following OPTIONS;</p>
<p><b>create</b></p>
<p>Create a new application skeleton with the name that is passed to it. This will create a new directory with all the files required to begin hacking. See the <b>GENERATED FILES</b> section for more information.</p>
<p><b>build</b></p>
<p>Build the application. See the <b>BUILDING</b> section for more information.</p>
<p><b>run</b></p>
<p>Start the application in the foreground. See the <b>RUNNING</b> section for more information.</p>
<p><b>reload</b></p>
<p>Reload the application. This is a shortcut to sending SIGHUP to the parent process (see kore_pid).</p>
<p><b>info</b></p>
<p>Show information about the application configuration. Namely; active flavor, output type, Kore features, Kore source and Kore binary.</p>
<p><b>clean</b></p>
<p>Cleanup the build files.</p>
<p><b>flavor</b></p>
<p>Switch between build flavors with the argument being the new flavor.</p>
<p><b>help</b></p>
<p>Show the help synopsis.</p>
 <h2>GENERATED FILES</h2>
<p>Executing the <b>create</b> command will generate several new files under the directory matching the application name specified.</p>
<p>These files are:</p>

<p><b>conf/build.conf</b></p><p>The build configuration.</p>
<p><b>conf/app.conf</b></p>
<p>The Kore application configuration.</p>
<p><b>src/app.c</b></p>
<p>The initial placeholder source code.</p>
<p><b>cert/server.pem</b></p>
<p>The self-signed auto-generated x509 certificate.</p>
<p><b>cert/key.pem</b></p>
<p>The key matching the self-signed x509 certificate.</p>
<p><b>dh2048.pem</b></p>
<p>The 2048-bit DH parameters used by TLS.</p> <p>Those files are:</p>

<p><b>kore.conf</b></p><p>The Kore application configuration.</p> 
<p><b>handlers.py</b></p><p>The initial placeholder python page handler.</p> 
<p><b>__init__.py</b></p><p>The python initialization code. Sets up the kore listener, etc.</p> 
<p><b>cert/server.pem</b></p><p>The self-signed auto-generated x509 certificate.</p> 
<p><b>cert/key.pem</b></p><p>The key matching the self-signed x509 certificate.</p> 
<p><b>dh2048.pem</b></p><p>The 2048-bit DH parameters used by TLS.</p> 
 <h2>BUILDING</h2>
<p>Executing the <b>build</b> command will build your application. How this happens is instructed by the <b>conf/build.conf</b> configuration file. This file supports the following directives:</p>

<p><b>single_binary</b> [yes|no]</p><p>If set to <b>yes</b> the build system will produce a single binary containing both your application code and the Kore code allowing you to distribute your application more easily.</p><p>If set to <b>no</b> the build system will produce a standard dynamically linked library that will be loaded into Kore at runtime.</p> 
<p><b>kore_source</b> [path]</p><p>Must be set to point to the a Kore source code directory. Used only if <b>single_binary</b> option is set to <b>yes</b>.</p><p><b>Example:</b> kore_source=/home/joris/src/kore</p> 
<p><b>kore_flavor</b> [build options]</p><p>Defines the build arguments for building Kore. Used only if <b>single_binary</b> option is set to <b>yes</b>.</p><p><b>Example:</b> kore_flavor=NOTLS=1</p> 
<p><b>cflags</b></p><p>Standard <b>CFLAGS</b> used when compiling the application source code.</p> 
<p><b>ldflags</b></p><p>Standard <b>LDFLAGS</b> used when linking the application source code.</p> <p>Note that the <b>build</b> command obeys the environment variables <b>CC</b> and <b>CXX</b></p>
 <h2>RUNNING</h2>
<p>Executing the <b>run</b> command will start your application in the foreground.</p>
<p>What binary it executes depends on whether or not the <b>single_binary</b> flag was set in build configuration. If the <b>single_binary</b> flag was enabled the <b>run</b> command will execute the binary produced by the build system. If the <b>single_binary</b> flag was not enabled the <b>run</b> command will execute the <b>$PREFIX/bin/kore</b> binary. In both cases the <b>run</b> command will pass the <b>-fnr</b> command line options to the binary.</p>
 <h2>EXAMPLES</h2>
<p>Changing flavor of the build;</p>

<p>$ kodev flavor osx</p>
<p>Building your application;</p>

<p>$ kodev build</p>
 <h2>REPORTING BUGS, CONTRIBUTING &amp;&amp; MORE</h2>
<p>If you run into any bugs, have suggestions or patches, please contact me at <b>&lt;joris@coders.se&gt;</b></p>
<p>More information can be found at <b>&lt;https://kore.io/&gt;</b></p>
 <h2>AUTHOR</h2>
<p><b>Kore</b> developed by Joris Vink <b>&lt;joris@coders.se&gt;</b></p>
<p>Manpage authored by Guy Nankivell <b>&lt;guynankivell@gmail.com&gt;</b></p>
 <h2>LICENCE</h2>
<p>Usage of this software is provided under the <b>ISC</b> license which may be found, with the source, at <b>&lt;https://github.com/jorisvink/kore&gt;</b></p>
