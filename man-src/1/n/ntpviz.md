---
title: "ntpviz(1)"
name: "ntpviz"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntpviz/"
description: "ntpviz – make visualizations of offset, jitter, etc. from stats file data"
---

<p>ntpviz – make visualizations of offset, jitter, etc. from stats file data</p> <h2>SYNOPSIS</h2>
<pre><code>ntpviz [OPTIONS]
         [-c | --clip]
         [-D DLVL | --debug DLVL]
         [-d LOGDIR[,LOGDIR]...]
         [-e endtime]
         [-g | --general]
         [-h | --help]
         [-n NAME | --name NAME]
         [-N | --nice]
         [-o OUTDIR | --outdir OUTDIR]
         [-p DAYS | --period DAYS]
         [-s STARTTIME | --starttime STARTTIME]
         [-T TERMINAL | --terminal TERMINAL]
         [-V | --version]
         [-w SIZE | --width SIZE]
         [--all-peer-jitters |
          --all-peer-offsets |
          --local-error |
          --local-freq-temps |
          --local-gps |
          --local-jitter |
          --local-offset |
          --local-offset-histogram |
          --local-offset-multiplot |
          --local-stability |
          --local-temps |
          --peer-jitters=hosts |
          --peer-offsets=hosts]
         [@OPTIONFILE]</code></pre><h2>DESCRIPTION</h2>
<p>ntpviz analyzes files in an NTP log directory and generates statistical plots from them. It can output either PNG images or the gnuplot programs to generate them to standard output. In its default mode it generates an HTML directory containing an index page and either (a) all plots, for a single statfiles directory, or (b) a subset of comparative plots for multiple directories.</p> <h3>Basic Options</h3>
<p>-c or --clip</p>
<p>Normally all data are plotted. This option limits the range of the plots to the data between 1% and 99%; this is useful for ignoring a few spikes in the data.</p>
<p>-d LOGDIR[,LOGDIR]... or --datadir LOGDIR[,LOGDIR]...</p>
<p>Specifies one or more logfile directories to examine; the default is the single directory /var/log/ntpstats.</p>
<p>-D DLVL or --debug DLVL</p>
<p>Set the debug level to DLVL. Larger DLVL leads to more verbosity.
<br/>
0 is the default, quiet except for all ERRORs and some WARNINGs.
<br/>
1 shows some environment info and basic program progress.
<br/>
2 leaves the plot file in the system temp directory.
<br/>
9 is painfully verbose. 9 also includes profile data.</p>
<p>-e TIME or --endtime TIME</p>
<p>With -s and -e you set the start and end times. TIME is either numeric POSIX time (seconds since the start of the epoch) or ISO 8601-style timestamps (yyyy-mmm-ddThh:mm:ss).
<br/>
The default end time is the last logfile entry timestamp.
<br/>
The default start time is computed as the end time minus DAYS.
<br/>
Alternatively, you may specify either -s or -e (but not both) and use -p to set the plot period in days.</p>
<p>-g or --generate</p>
<p>Run plot through gnuplot to make png. The default is to generate gnuplot programs.</p>
<p>-n STR or --name STR</p>
<p>Set the sitename shown in the plot title, and is effective only for the single-directory case. The default is the basename of the log directory.</p>
<p>-N or --nice</p>
<p>Run at the lowest possible priority. Only available on UNIX.</p>
<p>-o OUTDIR or --outdir OUTDIR</p>
<p>Set the directory for all output to be OUTDIR, if OUTDIR does not exist it gets created. The default OUTDIR is <i>ntpgraphs</i>. Warning: existing PNG files and index.html in the output directory will be clobbered.</p>
<p>-p DAYS or --period DAYS</p>
<p>The default DAYS is for 7 days. DAYS can be a floating point number, so &quot;-p 0.5&quot; plots 12 hours. DAYS is ignored if -s and -e are given.</p>
<p>-s TIME or --starttime TIME</p>
<p>See -e and -p.</p>
<p>-T TERMINAL or --terminal TERMINAL</p>
<p>Set the gnuplot terminal type for generating the graphs. Supported types are <i>gif</i>, <i>jpg</i>, <i>png</i>, <i>pngcairo</i>, and <i>svg</i>. The default is <i>png</i>. Some prefer <i>pngcairo</i> or <i>svg</i>.</p>
<p>-V or --version</p>
<p>Print program version and exit.</p>
<p>-w SIZE or --width SIZE</p>
<p>Set the size of the output plots. SIZE can be one of <i>s</i>, <i>m</i>, or <i>l</i>. <i>s</i> is for browser on small screens (1024x768). <i>m</i> for medium screens (1388x768). <i>l</i> for large screens (1920x1080). <i>m</i> is the default.</p> <h3>Individual Plots</h3>
<p>The plot options choose what graph is generated; invoke only one. By default, the gnuplot for the graph is reported; with -g you get the rendered PNG.</p>
<p>The following plots are available:</p>
<p>--all-peer-jitters</p>
<p>Report all peer jitters; this is a different option name from --peer-jitters only because of a limitation in the Python standard library.</p>
<p>--all-peer-offsets</p>
<p>Report all peer offsets; this is a different option name from --peer-offsets only because of a minor limitation in the Python standard library.</p>
<p>--local-error</p>
<p>Clock frequency offset from the loop statistics (field 4)</p>
<p>--local-freq-temps</p>
<p>Plot local frequency offset and local temperatures. This plot is only generated if there is a log file named temps in the log file directory.</p>
<p>--local-jitter</p>
<p>Clock time-jitter plot from the loop statistics (field 5).</p>
<p>--local-gps</p>
<p>Plot GPS Time Dilution of Precision (TDOP) and the number of satellites used (nSats). This plot is only generated if there is a log file named gpsd in the log file directory.</p>
<p>--local-offset</p>
<p>Clock time and clock frequency offsets from the loop statistics (fields 3 and 4).</p>
<p>--local-offset-histogram</p>
<p>Frequency histogram of distinct loopstats time offset values (field 3).</p>
<p>--local-offset-multiplot</p>
<p>Plot comparative local offsets for multiple directories.</p>
<p>--local-temps</p>
<p>Plot local temperatures. This plot is only generated if there is a log file named temps in the log file directory.</p>
<p>--local-stability</p>
<p>RMS frequency-jitter plot from the loop statistics (field 6); this is deviation from a root-mean-square extrapolation of the moving average of past frequency readings.</p>
<p>--peer-jitters=host1[,host2...]</p>
<p>Peer jitter from local clock time, from peerstats (field 7) A comma-separated list of peer names must follow. It is a fatal error for any of these names not to appear in peerstats.</p>
<p>--peer-offsets=host1[,host2...]</p>
<p>Peer offset from local clock time from peerstats (field 4). A comma-separated list of peer names or IP addresses must follow. It is a fatal error for any of these names not to appear in peerstats.</p>
<p>If no individual plot is specified, all plots and an index HTML page are generated into the output directory.</p>
<p>When an index is generated, ntpviz will look for a <i>header</i> and <i>footer</i> file in the output directory. Neither of these files are required. These files may contain arbitrary HTML.</p>
<p>The <i>header</i> file will be added almost at the top of the body of the generated index page, and the <i>footer</i> file will be added almost at the bottom of the body of the generated index page.</p>
<p>As a special exception, the default cron job in the ntpsec-ntpviz package has symlinks such that it uses /etc/ntpviz/day/header.html and /etc/ntpviz/week/header.html.</p>
<p>The contents are at the discretion of the operator. One might put links to other related web pages, or notes on the server OS, software versions, hardware configuration, etc. into either of these files, as desired.</p>
<p>The code includes various sanity checks and will bail out with a message to standard error on, for example, missing logfile data required for a plot.</p> <h3>Argument File</h3>
<p>Any command line options may also be placed into a command file. The command file name (OPTIONFILE) is prefixed on the command line with an atsign (@).</p>
<p>Each line in the command file should contain just one option. Multiple options per line are allowed but discouraged. Blank lines are allowed.</p>
<p>Comments may be added prepended with an octothorpe (#). Comments may appear on a new line, or trailing, after the # .</p>
<p>When an option takes a parameter, the option and parameter must be separated by an equal sign (=) or spaces.</p>
<p>These two ways to invoke ntpviz are equivalent:</p>
 <pre>$ ntpviz --period 1 --outdir day</pre>  <pre>$ cat day/config
--period=1
--outdir=day
$ ntpviz @day/config</pre> <h2>REQUIREMENTS</h2>
<p>Python and gnuplot. The plots will look better with the <i>liberation</i> font package installed.</p> <h2>AUTHORS</h2>
<p>Eric S. Raymond, Gary E. Miller, and Daniel Drown. The gnuplot in this package is largely based on templates in Daniel Drown’s <i>chrony-graph</i> project: <i></i> &lt;https://github.com/ddrown/chrony-graph/tree/ntpd&gt;</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<p>0</p>
<p>Successful program execution.</p>
<p>1</p>
<p>The operation failed, usually due to a missing logfile required for a plot.</p>
<p>2</p>
<p>Illegal command-line option.</p>
