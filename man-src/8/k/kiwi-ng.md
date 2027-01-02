---
title: "kiwi-ng(8)"
name: "kiwi-ng"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-ng/"
description: "kiwi – Creating Operating System Images"
---

<p>kiwi – Creating Operating System Images</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng -h | --help
kiwi-ng [--profile=&lt;name&gt;...]
        [--setenv=&lt;variable=value&gt;...]
        [--temp-dir=&lt;directory&gt;]
        [--target-arch=&lt;name&gt;]
        [--type=&lt;build_type&gt;]
        [--logfile=&lt;filename&gt;]
        [--logsocket=&lt;socketfile&gt;]
        [--loglevel=&lt;number&gt;]
        [--debug]
        [--debug-run-scripts-in-screen]
        [--color-output]
        [--config=&lt;configfile&gt;]
        [--kiwi-file=&lt;kiwifile&gt;]
    image &lt;command&gt; [&lt;args&gt;...]
kiwi-ng [--logfile=&lt;filename&gt;]
        [--logsocket=&lt;socketfile&gt;]
        [--loglevel=&lt;number&gt;]
        [--debug]
        [--debug-run-scripts-in-screen]
        [--color-output]
        [--config=&lt;configfile&gt;]
    result &lt;command&gt; [&lt;args&gt;...]
kiwi-ng [--profile=&lt;name&gt;...]
        [--setenv=&lt;variable=value&gt;...]
        [--shared-cache-dir=&lt;directory&gt;]
        [--temp-dir=&lt;directory&gt;]
        [--target-arch=&lt;name&gt;]
        [--type=&lt;build_type&gt;]
        [--logfile=&lt;filename&gt;]
        [--logsocket=&lt;socketfile&gt;]
        [--loglevel=&lt;number&gt;]
        [--debug]
        [--debug-run-scripts-in-screen]
        [--color-output]
        [--config=&lt;configfile&gt;]
        [--kiwi-file=&lt;kiwifile&gt;]
    system &lt;command&gt; [&lt;args&gt;...]
kiwi-ng -v | --version
kiwi-ng help</code></pre><h2>DESCRIPTION</h2>
<p>KIWI NG is an imaging solution that is based on an image XML description. A description can consist of a single <b>config.xml</b> or <b>.kiwi</b> file. It may also include additional files, such as scripts or configuration data.</p>
<p>A collection of example image descriptions can be found in the following GitHub repository: &lt;https://github.com/OSInside/kiwi-descriptions&gt;. Most of the descriptions provide a so-called appliance image. An appliance is a small, text-based image, including a predefined remote source setup to allow the installation of missing software components.</p>
<p>Although KIWI NG operates in two steps, the system build command combines both steps into one to make it easier to start with KIWI NG.</p>
<p>The first step is to prepare a directory that includes the contents of a new filesystem based on one or more software package sources. The second step uses the prepared contents of the new image root tree to create an output image.</p>
<p>KIWI NG supports the creation of the following image types:</p> <ul> <li>ISO Live Systems</li> <li>virtual disk for, e.g., cloud frameworks</li> <li>OEM expandable disk for system deployment from ISO or the network</li> <li>filesystem images for deployment in a PXE boot environment</li>
</ul><p>Depending on the image type, different disk formats and architectures are supported.</p> <h2>GLOBAL OPTIONS</h2> <dl> 
<dt><b>--color-output</b></dt> 
<dd>Uses escape sequences to print different types of information in colored output. for this option to work, the underlying terminal must support those escape characters. Error messages appear in red, warning messages in yellow, and debugging information is printed in light grey.</dd> 
<dt><b>--config<b>=</b></b><i><b>&lt;configfile&gt;</b></i></dt> 
<dd>Use the specified runtime configuration file. This does not replace the standard lookup: the file's settings take the highest precedence. A path that does not exist is an error. <p>Independent of <b>--config</b>, KIWI NG always reads and merges every one of the following files that exist, with later entries overriding earlier ones: <b>/usr/share/kiwi/kiwi.yml</b>, every <b>*.yml</b> in <b>/usr/share/kiwi/kiwi.yml.d/</b> (alphabetically), <b>/etc/kiwi.yml</b>, every <b>*.yml</b> in <b>/etc/kiwi.yml.d/</b> (alphabetically), and <b>~/.config/kiwi/config.yml</b>. Both drop-in directories are scanned whether or not the corresponding main file exists.</p> <p>Merging happens at the top level only: a file that defines a section replaces that whole section from earlier files, rather than merging the keys inside it. See The Runtime Configuration File for further details.</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Prints debug information on the command line. Same as: <b>--loglevel 10</b>.</dd> 
<dt><b>--debug-run-scripts-in-screen</b></dt> 
<dd>Runs scripts called by KIWI NG in a screen session.</dd> 
<dt><b>--logfile<b>=</b></b><i><b>&lt;filename&gt;</b></i></dt> 
<dd>Specifies the log file. The logfile contains detailed information about the process. The special call <b>--logfile stdout</b> sends all information to standard out instead of writing to a file.</dd> 
<dt><b>--logsocket<b>=</b></b><i><b>&lt;socketfile&gt;</b></i></dt> 
<dd>Sends log data to the specified Unix Domain socket in the same format as with <b>--logfile</b>.</dd> 
<dt><b>--loglevel<b>=</b></b><i><b>&lt;number&gt;</b></i></dt> 
<dd>Specifies the logging level as a number. Further info about the available log levels can be found at: &lt;https://docs.python.org/3/library/logging.html#logging-levels&gt;. Setting a log level displays all messages above the specified level.</dd>
</dl> 
<pre>----------------------------
| Level    | Numeric value |
----------------------------
| CRITICAL | 50            |
| ERROR    | 40            |
| WARNING  | 30            |
| INFO     | 20            |
| DEBUG    | 10            |
| NOTSET   | 0             |
----------------------------
</pre>
<dl> 
<dt><b>--profile<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Selects a profile to use. The specified profile must be part of the XML description. The option can be specified multiple times to allow a combination of profiles.</dd> 
<dt><b>--setenv<b>=</b></b><i><b>&lt;variable=value&gt;</b></i></dt> 
<dd>exports an environment variable and its value into the caller's environment. This option can be specified multiple times.</dd> 
<dt><b>--shared-cache-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>Specifies an alternative shared cache directory. The directory is shared via bind mount between the build host and image root system, and it contains information about package repositories and their cache and metadata. The default location is <b>/var/cache/kiwi</b>. This option is only accepted for the <b>system</b> service.</dd> 
<dt><b>--temp-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>Specifies an alternative base temporary directory. The provided path is used as a base directory to store temporary files and directories. The default is <b>/var/tmp</b>.</dd> 
<dt><b>--target-arch<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Specifies an image architecture. By default, the host architecture is used as the image architecture. If the specified architecture name does not match the host architecture (thus requesting a cross-architecture image build), you must configure the support for the image architecture and binary format on the building host. This must be done during the preparation stage, and it is beyond the scope of KIWI NG.</dd> 
<dt><b>--type<b>=</b></b><i><b>&lt;build_type&gt;</b></i></dt> 
<dd>Selects an image build type. The specified build type must be configured as part of the XML description.</dd> 
<dt><b>--kiwi-file<b>=</b></b><i><b>&lt;kiwifile&gt;</b></i></dt> 
<dd>The basename of the kiwi file that contains the main image configuration elements. If not specified, kiwi uses a file named <b>config.xml</b> or a file matching <b>*.kiwi</b>.</dd> 
<dt><b>-v<b>,</b><b> --version</b></b></dt> 
<dd>Show the program version.</dd>
</dl><p>help</p> <p>Show the manual page for the given service and command.</p><h2>EXAMPLE</h2> 
<pre>$ git clone https://github.com/OSInside/kiwi
$ sudo kiwi-ng system build \
    --description kiwi/build-tests/x86/leap/test-image-disk \
    --set-repo https://download.opensuse.org/distribution/leap/16.0/repo/oss \
    --target-dir /tmp/myimage
</pre>
<h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>
