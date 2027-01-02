---
title: "flent-gui(1)"
name: "flent-gui"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flent-gui/"
description: "flent – Flent: The FLExible Network Tester"
---

<p>flent – Flent: The FLExible Network Tester</p> <h2>INTRODUCTION</h2>
<p>Flent is a wrapper around <i>netperf</i> and similar tools to run predefined tests and aggregate and plot the results. It defines several tests that can be run against one or more hosts, primarily targeted at testing for the presence of bufferbloat under various conditions.</p>
<p>The aggregated data is saved in (gzipped) JSON format for later processing and/or import into other tools. The JSON format is documented below.</p>
<p>Apart from the JSON format, the data can be output as csv values, emacs org mode tables or plots. Each test can specify several different plots, including time-series plots of the values against each other, as well as CDF plots of (e.g.) ping times.</p>
<p>Plots can be output to the formats supported by matplotlib by specifying the output filename with <b>-o</b> <i>output.{png,ps,pdf,svg}</i>. If no output file is specified, the plot is displayed using matplotlib’s interactive plot browser, which also allows saving of the output (in .png format).</p> <h3>Requirements</h3>
<p>Flent runs on Python, versions 2.7+ and 3.3+. Plotting requires a functional <b>matplotlib</b> installation (but everything else can run without <b>matplotlib</b>). For the interactive plot viewer, a graphical display (and suitably configured <b>matplotlib</b>) is required.</p>
<p>Most tests employ the <b>netperf</b> benchmarking tool to run the tests. Version 2.6 or higher is required, and netperf must be compiled with the <b>--enable-demo</b> option passed to <b>./configure</b>. Some tests use iperf in addition to, or instead of netperf. Both tools must be available in the <b>PATH</b>.</p>
<p>For ICMP ping measurements, the version of ping employed must support output timestamping (the -D parameter to GNU ping). This is not supported by the BSD and OSX versions of ping. As an alternative to the regular ping command, the <b>fping</b> utility (see &lt;http://fping.org&gt;) can be employed. In that case fping must be version 3.5 or greater. Flent will attempt to detect the presence of fping in the <b>PATH</b> and check for support for the -D parameter. If this check is successful, <b>fping</b> will be employed for ping data, otherwise the system ping will be used.</p>
<p>The <b>irtt</b> tool is highly recommended for UDP measurements. See &lt;https://github.com/peteheist/irtt&gt;. Flent will automatically detect if irtt is available in the <b>PATH</b> and use it if it is detected. Note that the server component of irtt needs to be running on the target host(s) as well.</p> <h2>RUNNING FLENT</h2>
<p>When run, flent must be supplied either (a) a test name and one or more host names to connect to, or (b) one or more input files containing data from previous runs to post-process.</p>
<p>Test names, hostnames and input file names can all be specified as unqualified arguments, and flent will do its best to guess which is which. For each argument, if it is an existing file, it is assumed to be an input file, if it is the name of an existing test configuration it’s assumed to be a test name, and if neither of those are true, it is assumed to be a host name. The <b>-i</b> and <b>-H</b> switches can be used to explicitly specify the interpretation of an argument.</p> <h3>Invocation</h3>
<p><b>flent</b> [<i>options</i>] <i>&lt;host|test|input file</i> ...<i>&gt;</i></p> <h3>General options</h3> <dl> 
<dt><b>-o OUTPUT, --output=OUTPUT</b></dt> 
<dd>File to write processed output to (default standard out).</dd>
</dl><dl> 
<dt><b>-D DATA_DIR, --data-dir=DATA_DIR</b></dt> 
<dd>Directory to store data files in. Defaults to the current directory.</dd>
</dl><dl> 
<dt><b>-i INPUT, --input=INPUT</b></dt> 
<dd>File to read input from (instead of running tests). Input files can also be specified as unqualified arguments without using the <b>-i</b> switch.</dd>
</dl><dl> 
<dt><b>-f FORMAT, --format=FORMAT</b></dt> 
<dd>Select output format (plot, csv, org_table, stats). Default is no processed output (just writes the JSON data file).</dd>
</dl><dl> 
<dt><b>-p PLOT, --plot=PLOT</b></dt> 
<dd>Select which plot to output for the given test (implies <b>-f</b> plot). Use the <b>--list-plots</b> option to see available plots.</dd>
</dl><dl> 
<dt><b>-t TITLE, --title-extra=TITLE</b></dt> 
<dd>Text to add to plot title and data file name.</dd>
</dl><dl> 
<dt><b>-n NOTE, --note=NOTE</b></dt> 
<dd>Add arbitrary text as a note to be stored in the JSON data file (under the <i>NOTE</i> key in the metadata object).</dd>
</dl><dl> 
<dt><b>-r RCFILE, --rcfile=RCFILE</b></dt> 
<dd>Load configuration data from <i>RCFILE</i> (default <i>~/.flentrc</i>). See section below for information on the rc file format.</dd>
</dl><dl> 
<dt><b>-x, --extended-metadata</b></dt> 
<dd>Collect extended metadata and store it with the data file. May include details of your machine you don’t want to distribute; see the section on the data format below.</dd>
</dl><dl> 
<dt><b>--remote-metadata=HOSTNAME</b></dt> 
<dd>Collect extended metadata from a remote host. <i>HOSTNAME</i> is passed verbatim to ssh, so can include hosts specified in ~/.ssh/config. Note that gathering the data can take some time, since it involves executing several remote commands. This option can be specified multiple times and implies <b>--extended-metadata</b>.</dd>
</dl><dl> 
<dt><b>--gui</b></dt> 
<dd>Run the flent GUI. All other options are used as defaults in the GUI, but can be changed once it is running. The GUI can also be started by running the <b>flent-gui</b> binary. For more information on the GUI, see the The Flent GUI section.</dd>
</dl><dl> 
<dt><b>--new-gui-instance</b></dt> 
<dd>Start a new GUI instance. Otherwise, flent will try to connect to an already running GUI instance and have that load any new data files specified as arguments. Implies <b>--gui</b> when passed on the command line, but not when set in the rc file. Note that when multiple GUI instances are running, there is no guarantee as to which instance will get a subsequent open request (if run again without <b>--new-gui-instance</b>).</dd>
</dl><dl> 
<dt><b>--gui-no-defer</b></dt> 
<dd>Normally, the GUI defers redrawing plots until they are needed to avoid redrawing all open plots every time an option changes. This switch turns off that optimisation in favour of always redrawing everything straight away. This is useful when loading a bunch of plots from the command line and then wanting to flip through them without drawing delay.</dd>
</dl><dl> 
<dt><b>-b BATCH_NAME, --batch-name=BATCH_NAME</b></dt> 
<dd>Run test batch BATCH_NAME (must be specified in a batch file loaded by the <b>--batch-file</b> option). Can be supplied multiple times.</dd>
</dl><dl> 
<dt><b>-B BATCH_FILE, --batch-file=BATCH_FILE</b></dt> 
<dd>Load batch file BATCH_FILE. Can be specified multiple times, in which case the files will be combined (with identically-named sections being overridden by later files). See appropriate section below for an explanation of the batch file format.</dd>
</dl><dl> 
<dt><b>--batch-override=key=value</b></dt> 
<dd>Override parameter ’key’ in the batch config and set it to ’value’. The key name will be case folded to lower case. Can be specified multiple times.</dd>
</dl><dl> 
<dt><b>--batch-dry-run</b></dt> 
<dd>Dry batch run. Prints what would be done, but doesn’t actually run any tests.</dd>
</dl><dl> 
<dt><b>--batch-verbose</b></dt> 
<dd>Be verbose during batch run: Print all commands executed.</dd>
</dl><dl> 
<dt><b>--batch-no-shuffle</b></dt> 
<dd>Do not randomise the order of test runs within each batch.</dd>
</dl><dl> 
<dt><b>--batch-repetitions=REPETITIONS</b></dt> 
<dd>Shorthand for <b>--batch-override</b> <b>'repetitions=REPETITIONS’</b>.</dd>
</dl><dl> 
<dt><b>--batch-title=TITLE</b></dt> 
<dd>Shorthand for <b>--batch-override</b> <b>'batch_title=TITLE’</b>.</dd>
</dl><dl> 
<dt><b>--batch-resume=DIR</b></dt> 
<dd>Try to resume a previously interrupted batch run. The argument is the top-level output directory from the previous run. <p>This will attempt to find a data file in the resume directory and load the BATCH_TIME from the previous run from that and continue. The assumption is that the output directory and filenames are generated from the batch time, so that they will match with the previous run when the same time is used. Then, tests for which data files already exist will be skipped on this run. If the rest of the batch invocation is different from the one being resumed, results may not be what you want.</p> <p>There's a check to ensure that the generated output path is a subdirectory of the resume directory, and the whole run will be aborted if it isn't.</p> </dd>
</dl><h3>Test configuration options</h3>
<p>These options affect the behaviour of the test being run and have no effect when parsing input files.</p> <dl> 
<dt><b>-H HOST, --host=HOST</b></dt> 
<dd>Host to connect to for tests. For tests that support it, multiple hosts can be specified by supplying this option multiple times. Hosts can also be specified as unqualified arguments; this parameter guarantees that the argument be interpreted as a host name (rather than being subject to auto-detection between input files, hostnames and test names).</dd>
</dl><dl> 
<dt><b>--local-bind=IP</b></dt> 
<dd>Local hostname or IP address to bind to (for test tools that support this). Can be specified multiple times for tests that connect to more than one host; if it is, it must be specified as many times as there are hosts.</dd>
</dl><dl> 
<dt><b>--remote-host=idx=HOSTNAME</b></dt> 
<dd>A remote hostname to connect to when starting a test. The idx is the runner index, which is assigned sequentially to each <i>runner</i> (and so it is <i>not</i> the same as the sequence of hostnames). Look for the 'IDX' key in SERIES_META for a test get the idx used here, but note that the idx assignment depends on the exact arguments to the test. <p>This works by simply prepending 'ssh HOSTNAME' to the runner command, so it relies on the same binaries being in the same places on both machines, and won't work for all runners.</p> <p>This option can be specified multiple times to have multiple runners run on remote hosts.</p> </dd>
</dl><dl> 
<dt><b>-l LENGTH, --length=LENGTH</b></dt> 
<dd>Base test length (some tests may add some time to this).</dd>
</dl><dl> 
<dt><b>-s STEP_SIZE, --step-size=STEP_SIZE</b></dt> 
<dd>Measurement data point step size.</dd>
</dl><dl> 
<dt><b>-d DELAY, --delay=DELAY</b></dt> 
<dd>Number of seconds to delay parts of test (such as bandwidth loaders).</dd>
</dl><dl> 
<dt><b>-4, --ipv4</b></dt> 
<dd>Use IPv4 for tests (some tests may ignore this).</dd>
</dl><dl> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Use IPv6 for tests (some tests may ignore this).</dd>
</dl><dl> 
<dt><b>--socket-timeout=SOCKET_TIMEOUT</b></dt> 
<dd>Socket timeout (in seconds) used for UDP delay measurement, to prevent stalls on packet loss. Only enabled if the installed netperf version is detected to support this (requires SVN version of netperf). <p>For the default value, see the output of flent <b>-h</b>. The value of this parameter is an implicit upper bound on how long a round-trip time that can be measured. As such you may need to adjust it if you are experiencing latency above the default value. Set to 0 to disable.</p> </dd>
</dl><dl> 
<dt><b>--send-size=SEND_SIZE</b></dt> 
<dd>Send size (in bytes) used for TCP tests. Netperf uses the socket buffer size by default, which if too large can cause spikes in the throughput results. Lowering this value will increase CPU usage but also improves the fidelity of the throughput results without having to decrease the socket buffer size. <p>Can be specified multiple times, with each value corresponding to a stream of a test. If only specified once, the same value will be applied to all flows.</p> </dd>
</dl><dl> 
<dt><b>--test-parameter=key=value</b></dt> 
<dd>Arbitrary test parameter in key=value format. Key will be case folded to lower case. The values are stored with the results metadata, and so can be used for storing arbitrary information relevant for a particular test run. <p>In addition to serving as simple metadata, the test parameters can also affect the behaviour of some test configurations. See the Supplied Tests section for information on these.</p> <p>This option can be specified multiple times to set multiple test parameters.</p> </dd>
</dl><dl> 
<dt><b>--swap-up-down</b></dt> 
<dd>Switch upstream and downstream directions for data transfer. This means that ’upload’ will become ’download’ and vice versa. Works by exchanging netperf <b>TCP_MAERTS</b> and <b>TCP_STREAM</b> parameters, so only works for tests that employ these as their data transfer, and only for the TCP streams.</dd>
</dl><dl> 
<dt><b>--socket-stats</b></dt> 
<dd>Parse socket stats during test. This will capture and parse socket statistics for all TCP upload flows during a test, adding TCP cwnd and RTT values to the test data. Requires the 'ss' utility to be present on the system, and can fail if there are too many simultaneous upload flows; which is why this option is not enabled by default.</dd>
</dl><dl> 
<dt><b>--marking-name</b></dt> 
<dd>Define a new symbolic name that can be used when specifying flow markings using the 'markings' test parameter. This can be used to make it easier to specify custom diffserv markings on flows by using symbolic names for each marking value instead of the hex codes. Values specified here will be used in addition to the common values (listed below), and cannot override the built-in names. Names will be case-folded when matching. <p>The list of symbolic markings natively supported, along with their hex expansions, are:</p> </dd>
</dl> 
<pre>AF11: 0x28    CS0: 0x00
AF12: 0x30    CS1: 0x20
AF13: 0x38    CS2: 0x40
AF21: 0x48    CS3: 0x60
AF22: 0x50    CS4: 0x80
AF23: 0x58    CS5: 0xa0
AF31: 0x68    CS6: 0xc0
AF32: 0x70    CS7: 0xe0
AF33: 0x78    EF:  0xb8
AF41: 0x88
AF42: 0x90
AF43: 0x98
</pre>
<p>Note that the hexadecimal values denote the value of the full ToS byte (including the two ECN bits), so they need to be right-shifted by two bits to get the corresponding diffserv code points.</p><h3>Plot configuration options</h3>
<p>These options are used to configure the appearance of plot output and only make sense combined with <b>-f</b> <i>plot</i>.</p> <dl> 
<dt><b>--label-x=LABEL</b></dt> 

</dl><dl> 
<dt><b>--label-y=LABEL</b></dt> 
<dd>Override the figure axis labels. Can be specified twice, corresponding to figures with multiple axes.</dd>
</dl><dl> 
<dt><b>-I, --invert-latency-y</b></dt> 
<dd>Invert latency data series axis (typically the Y-axis), making plots show ’better' values upwards.</dd>
</dl><dl> 
<dt><b>-z, --zero-y</b></dt> 
<dd>Always start Y axis of plot at zero, instead of autoscaling the axis. Autoscaling is still enabled for the upper bound. This also disables log scale if enabled.</dd>
</dl><dl> 
<dt><b>--log-scale={log2,log10}</b></dt> 
<dd>Use the specified logarithmic scale on plots.</dd>
</dl><dl> 
<dt><b>--norm-factor=FACTOR</b></dt> 
<dd>Data normalisation factor. Divide all data points by this value. Can be specified multiple times, in which case each value corresponds to a data series.</dd>
</dl><dl> 
<dt><b>--bounds-x=BOUNDS</b></dt> 

</dl><dl> 
<dt><b>--bounds-y=BOUNDS</b></dt> 
<dd>Specify bounds of the plot axes. If specifying one number, that will become the upper bound. Specify two numbers separated by a comma to specify both upper and lower bounds. To specify just the lower bound, add a comma afterwards. Can be specified twice, corresponding to figures with multiple axes.</dd>
</dl><dl> 
<dt><b>-S, --scale-mode</b></dt> 
<dd>Treat file names (except for the first one) passed as unqualified arguments as if passed as <b>--scale-data</b> (default as if passed as <b>--input</b>).</dd>
</dl><dl> 
<dt><b>--concatenate</b></dt> 
<dd>Concatenate multiple result sets into one data series. This means that each data file will have its time axis shifted by the preceding series duration and appended to the first data set specified. Only works for data sets from the same test, obviously.</dd>
</dl><dl> 
<dt><b>--absolute-time</b></dt> 
<dd>Plot data points with absolute UNIX time on the x-axis. This requires the absolute starting time for the test run to be stored in the data file, and so it won’t work with data files that predates this feature.</dd>
</dl><dl> 
<dt><b>--subplot-combine</b></dt> 
<dd>When plotting multiple data series, plot each one on a separate subplot instead of combining them into one plot. This mode is not supported for all plot types, and only works when <b>--scale-mode</b> is disabled.</dd>
</dl><dl> 
<dt><b>--skip-missing-series</b></dt> 
<dd>Skip missing series entirely from bar plots, instead of leaving an empty space for it.</dd>
</dl><dl> 
<dt><b>--no-print-n</b></dt> 
<dd>Do not print the number of data points on combined plots. When using plot types that combines results from several test runs, the number of data series in each combined data point is normally added after the series name, (n=X) for X data series. This option turns that off.</dd>
</dl><dl> 
<dt><b>--no-annotation</b></dt> 
<dd>Exclude annotation with hostnames, time and test length from plots.</dd>
</dl><dl> 
<dt><b>--figure-note=NOTE, --fig-note=NOTE</b></dt> 
<dd>Add a note (arbitrary text) to the bottom-left of the figure.</dd>
</dl><dl> 
<dt><b>--no-title</b></dt> 
<dd>Exclude title from plots.</dd>
</dl><dl> 
<dt><b>--override-title=TITLE</b></dt> 
<dd>Override plot title with this string. Completely discards the configured title (from the test configuration), as well as the title stored in the data set, and replaces it with the value supplied here. This is useful to override the plot title <i>at the time of plotting</i>, for instance to add a title to an aggregate plot from several data series. When this parameter is specified, <b>--no-title</b> has no effect.</dd>
</dl><dl> 
<dt><b>--no-labels</b></dt> 
<dd>Hides tick labels from box and bar plots.</dd>
</dl><dl> 
<dt><b>--no-markers</b></dt> 
<dd>Don’t use line markers to differentiate data series on plots.</dd>
</dl><dl> 
<dt><b>--no-legend</b></dt> 
<dd>Exclude legend from plots.</dd>
</dl><dl> 
<dt><b>--horizontal-legend</b></dt> 
<dd>Place a horizontal legend below the plot instead of a vertical one next to it. Doesn't always work well if there are too many items in the legend.</dd>
</dl><dl> 
<dt><b>--legend-title=LEGEND_TITLE</b></dt> 
<dd>Override legend title on plot.</dd>
</dl><dl> 
<dt><b>--legend-placement=LEGEND_PLACEMENT</b></dt> 
<dd>Control legend placement. Enabling this option will place the legend inside the plot at the specified location. Can be one of 'best', 'upper right', 'upper left', 'lower left', 'lower right', 'right', 'center left', 'center right', 'lower center', 'upper center' or 'center'.</dd>
</dl><dl> 
<dt><b>--legend-columns=LEGEND_COLUMNS</b></dt> 
 
<dt><b>Set the number of columns in the legend.</b></dt> 

</dl><dl> 
<dt><b>--reverse-legend</b></dt> 
<dd>Reverse the order of items in the legend. This can be useful to make the legend order match the data series in some cases.</dd>
</dl><dl> 
<dt><b>--filter-legend</b></dt> 
<dd>Filter legend labels by removing the longest common substring from all entries. This is not particularly smart, so use with care.</dd>
</dl><dl> 
<dt><b>--replace-legend=src=dest</b></dt> 
<dd>Replace 'src' with 'dst' in legends. Can be specified multiple times.</dd>
</dl><dl> 
<dt><b>--filter-regexp=REGEXP</b></dt> 
<dd>Filter the plot legend by the supplied regular expression (removing any text from the legend that matches the expression). Can be specified multiple times, in which case the filters will be applied in the order specified. Note that for combining several plot results, the regular expression is also applied before the grouping logic, meaning that a too wide filter can mess up the grouping.</dd>
</dl><dl> 
<dt><b>--override-label=LABEL</b></dt> 
<dd>Override dataset label. Can be specified multiple times when multiple datasets are being plotted, in which case the order of labels corresponds to the order of datasets. <p>Like <b>--override-title</b>, this is applied <i>at the time of plotting</i>.</p> </dd>
</dl><dl> 
<dt><b>--filter-series=SERIES</b></dt> 
<dd>Filter out specified series from plot. Can be specified multiple times.</dd>
</dl><dl> 
<dt><b>--split-group=LABEL</b></dt> 
<dd>Split data sets into groups when creating box plots. Specify this option multiple times to define the new groups; the value of each option is the group name. <p>Say you're plotting nine datasets which are really testing two variables with three values each. In this case, it can be useful to have the box plot of the results be split into three parts (corresponding to the values of one variable) with each three boxes in each of them (corresponding to the values of the second variable). This option makes this possible; simply specify it three times with the labels to be used for the three groups.</p> <p>A constraint on this option is that the number of datasets being plotted must be divisible by the number of groups.</p> </dd>
</dl><dl> 
<dt><b>--colours=COLOURS</b></dt> 
<dd>Comma-separated list of colours to be used for the plot colour cycle. Can be specified in any format understood by matplotlib (including HTML hex values prefixed with a #). <p>Yes, this option uses British spelling. No, American spelling is not supported.</p> </dd>
</dl><dl> 
<dt><b>--override-colour-mode=MODE</b></dt> 
<dd>Override colour_mode attribute. This changes the way colours are assigned to bar plots. The default is 'groups' which assigns a separate colour to each group of data series. The alternative is 'series' which assigns a separate colour to each series, repeating them for each data group.</dd>
</dl><dl> 
<dt><b>--override-group-by=GROUP</b></dt> 
<dd>Override the <b>group_by</b> setting for combination plots. This is useful to, for instance, switch to splitting up combined data sets by batch run instead of by file name.</dd>
</dl><dl> 
<dt><b>--combine-save-dir=DIRNAME</b></dt> 
<dd>When doing a combination plot save the intermediate data to <b>DIRNAME</b>. This can then be used for subsequent plotting to avoid having to load all the source data files again on each plot.</dd>
</dl><dl> 
<dt><b>--figure-width=FIG_WIDTH</b></dt> 
<dd>Figure width in inches. Used when saving plots to file and for default size of the interactive plot window.</dd>
</dl><dl> 
<dt><b>--figure-height=FIG_HEIGHT</b></dt> 
<dd>Figure height in inches. Used when saving plots to file and for default size of the interactive plot window.</dd>
</dl><dl> 
<dt><b>--figure-dpi=FIG_DPI</b></dt> 
<dd>Figure DPI. Used when saving plots to raster format files.</dd>
</dl><dl> 
<dt><b>--fallback-layout</b></dt> 
<dd>Use the fallback layout engine (tight_layout built in to matplotlib). Use this if text is cut off on saved figures. The downside to the fallback engine is that the size of the figure (as specified by <b>--figure-width</b> and <b>--figure-height</b>) is no longer kept constant.)</dd>
</dl><dl> 
<dt><b>--no-matplotlibrc</b></dt> 
<dd>Don’t load included matplotlibrc values. Use this if autodetection of custom matplotlibrc fails and flent is inadvertently overriding rc values.</dd>
</dl><dl> 
<dt><b>--no-hover-highlight</b></dt> 
<dd>Don't highlight data series on hover in interactive plot views. Use this if redrawing is too slow, or the highlighting is undesired for other reasons.</dd>
</dl><dl> 
<dt><b>--scale-data=SCALE_DATA</b></dt> 
<dd>Additional data files to consider when scaling the plot axes (for plotting several plots with identical axes). Note, this displays only the first data set, but with axis scaling taking into account the additional data sets. Can be supplied multiple times; see also <b>--scale-mode</b>.</dd>
</dl><h3>Test tool-related options</h3> <dl> 
<dt><b>--control-host=HOST</b></dt> 
<dd>Hostname for the test control connection (for test tools that support this). Default: First hostname of test target. <p>When running tests that uses D-ITG as a test tool (such as the voip-* tests), this switch controls where flent will look for the D-ITG control server (see section below on running tests with D-ITG). For Netperf-based tests, this option is passed to Netperf to control where to point the control connection. This is useful to, for instance, to run the control server communication over a separate control network so as to not interfere with test traffic.</p> <p>There is also a per-flow setting for this for tests that connect to multiple hosts; see the <i>control_hosts</i> test parameter in Supplied Tests. If both are set, the per-flow setting takes precedence for those tests that use it.</p> </dd>
</dl><dl> 
<dt><b>--control-local-bind=IP</b></dt> 
<dd>Local hostname or IP to bind control connection to (for test tools that support it; currently netperf). If not supplied, the value for <b>--local-bind</b> will be used. Note that if this value is passed but <b>--local-bind</b> is <i>not</i>, netperf will use the value specified here to bind the data connections to as well.</dd>
</dl><dl> 
<dt><b>--netperf-control-port=PORT</b></dt> 
<dd>Port for Netperf control server. Default: 12865.</dd>
</dl><dl> 
<dt><b>--ditg-control-port=PORT</b></dt> 
<dd>Port for D-ITG control server. Default: 8000.</dd>
</dl><dl> 
<dt><b>--ditg-control-secret=SECRET</b></dt> 
<dd>Secret for D-ITG control server authentication. Default: ’’.</dd>
</dl><dl> 
<dt><b>--http-getter-urllist=FILENAME</b></dt> 
<dd>When running HTTP tests, the http-getter tool is used to fetch URLs (see &lt;https://github.com/tohojo/http-getter&gt;). This option specifies the filename containing the list of HTTP URLs to get. Can also be a URL, which will then be downloaded as part of each test iteration. If not specified, this is set to &lt;http:/&gt;/&lt;hostname&gt;/filelist.txt where &lt;hostname&gt; is the first test hostname.</dd>
</dl><dl> 
<dt><b>--http-getter-dns-servers=DNS_SERVERS</b></dt> 
<dd>DNS servers to use for http-getter lookups. Format is host[:port][,host[:port]]... This option will only work if libcurl supports it (needs to be built with the ares resolver). Default is none (use the system resolver).</dd>
</dl><dl> 
<dt><b>--http-getter-timeout=MILLISECONDS</b></dt> 
<dd>Timeout for HTTP connections. Default is to use the test length.</dd>
</dl><dl> 
<dt><b>--http-getter-workers=NUMBER</b></dt> 
<dd>Number of workers to use for getting HTTP urls. Default is 4.</dd>
</dl><dl> 
<dt><b>--irtt-sampling-interval=MILLISECONDS</b></dt> 
<dd>Override the sampling interval passed to irtt, in milliseconds. Can be used to run irtt with a higher sampling frequency than the rest of the test. If set, this will override the sampling interval for all instances of irtt used in the test.</dd>
</dl><h3>Misc and debugging options:</h3> <dl> 
<dt><b>-L LOG_FILE, --log-file=LOG_FILE</b></dt> 
<dd>Write debug log (test program output) to log file.</dd>
</dl><dl> 
<dt><b>--list-tests</b></dt> 
<dd>List available tests and exit.</dd>
</dl><dl> 
<dt><b>--list-plots</b></dt> 
<dd>List available plots for selected test and exit.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Show Flent version information and exit.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose logging to console.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Disable normal logging to console (and only log warnings and errors).</dd>
</dl><dl> 
<dt><b>--debug-error</b></dt> 
<dd>Print full exception backtraces to console.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage help message and exit.</dd>
</dl><h3>Signals</h3>
<p>Flent will abort what it is currently doing on receiving a <b>SIGINT</b> -- this includes killing all runners, cleaning up temporary files and shutting down as gracefully as possible. Runners are killed with <b>SIGTERM</b> in this mode, and their output is discarded. If a batch run is in progress, the current test will be interrupted in this way, and the rest of the batch run is aborted. Previously completed tests and their results are not aborted. Post-commands marked as ’essential’ will be run after the test is interrupted. Additionally, flent converts <b>SIGTERM</b> into <b>SIGINT</b> internally and reacts accordingly.</p>
<p>Upon receiving a <b>SIGUSR1</b>, flent will try to gracefully abort the test it is currently running, and parse the output of the runners to the extent that any such output exists. That is, each runner will be killed by a <b>SIGINT</b>, which will cause a graceful shutdown for at least ping and netperf (although netperf running in <i>TCP_MAERTS</i> mode will bug out when interrupted like this, so end-of-tests statistics will be missing). Flent will only react once to a <b>SIGUSR1</b>, sending exactly one <b>SIGINT</b> to the active runners, then wait for them to exit. This may take several seconds in the case of netperf. If the runners for some reason fail to exit, flent will be stuck and will need to be killed with <b>SIGINT</b>. If running in batch mode, <b>SIGUSR1</b> will only affect the currently running test; subsequent tests will still be run.</p> <h2>SUPPLIED TESTS</h2>
<p>Test are supplied as Python files and can specify commands to run etc. For a full list of the tests supported by flent, see the <b>--list-tests</b> option.</p> <h3>The Realtime Response Under Load (RRUL) test</h3>
<p>This test exists in a couple of variants and is a partial implementation of the RRUL specification as written by Dave Taht (see &lt;https://www.bufferbloat.net/projects/bloat/wiki/RRUL_Spec/&gt;). It works by running RTT measurement using ICMP ping and UDP roundtrip time measurement, while loading up the link with eight TCP streams (four downloads, four uploads). This quite reliably saturates the measured link (wherever the bottleneck might be), and thus exposes bufferbloat when it is present.</p> <h3>Simple TCP flow tests</h3>
<p>These tests combine a TCP flow (either in one direction, or both) with an ICMP ping measurement. It’s a simpler test than RRUL, but in some cases the single TCP flow can be sufficient to saturate the link.</p> <h3>UDP flood test</h3>
<p>This test runs <i>iperf</i> configured to emit 100Mbps of UDP packets targeted at the test host, while measuring RTT using ICMP ping. It is useful for observing latency in the face of a completely unresponsive packet stream.</p> <h3>Test parameters</h3>
<p>Some test parameters (set with <b>--test-parameter</b> ) affect the way tests behave. These are:</p> <dl> 
<dt><b>upload_streams</b></dt> 

</dl><dl> 
<dt><b>download_streams</b></dt> 

</dl><dl> 
<dt><b>bidir_streams</b></dt> 
<dd>These set the number of streams for the tests that are configurable. The <b>tcp_nup</b>, <b>tcp_ndown</b> and <b>rrul_be_nflows</b> tests understand <b>upload_streams</b> and <b>download_streams</b>, while the <b>rrul_var</b> test understands <b>bidir_streams</b>. If any of these parameter is set to the special value <b>num_cpus</b> the number of streams will be set to the number of CPUs on the system (if this information is available).</dd>
</dl><dl> 
<dt><b>tcp_cong_control</b></dt> 
<dd>Set the congestion control used for TCP flows, for platforms that supports setting it. This can be specified as a simple string to set the same value for upstream and downstream, or two comma-separated values to set it separately for the upstream and downstream directions. On Linux, any value in the sysctl <b>net.ipv4.tcp_allowed_congestion_control</b> can be used. <p>If a congestion control is specified that is not available on the system running the test, setting it will simply fail. In addition, some tests override the congestion control for one or more flows. The actual congestion control used is stored in the <b>CONG_CONTROL</b> per-test metadata field.</p> </dd>
</dl><dl> 
<dt><b>udp_bandwidth</b></dt> 

</dl><dl> 
<dt><b>udp_bandwidths</b></dt> 

</dl><dl> 
<dt><b>udp_pktsize</b></dt> 

</dl><dl> 
<dt><b>udp_pktsizes</b></dt> 
<dd>This sets the bandwidth and packet size of each UDP stream in the <b>udp_*</b> tests. The option is passed to <b>iperf</b> so can be in any syntax the iperf understands (e.g. <b>20M</b> for 20 Mbps). <p>When running multiple UDP streams use the plural versions of the options (<b>udp_bandwidths</b> and <b>udp_pktsizes</b>) to specify individual per-stream values (comma-separated per stream), or the singular versions to specify the same value for all streams.</p> </dd>
</dl><dl> 
<dt><b>burst_length</b></dt> 

</dl><dl> 
<dt><b>burst_ports</b></dt> 

</dl><dl> 
<dt><b>burst_psize</b></dt> 

</dl><dl> 
<dt><b>burst_tos</b></dt> 
<dd>These set the length, number of ports to use, packet size and TOS value for the packet bursts generated in the <b>burst*</b> tests.</dd>
</dl><dl> 
<dt><b>cpu_stats_hosts</b></dt> 

</dl><dl> 
<dt><b>netstat_hosts</b></dt> 

</dl><dl> 
<dt><b>qdisc_stats_hosts</b></dt> 

</dl><dl> 
<dt><b>wifi_stats_hosts</b></dt> 
<dd>These set hostnames to gather statistics from from during the test. The hostnames are passed to SSH, so can be anything understood by SSH (including using <b>username@host</b> syntax, or using hosts defined in <b>~/.ssh/config</b>). This will attempt to run remote commands on these hosts to gather the required statistics, so passwordless login has to be enabled for. Multiple hostnames can be specified, separated by commas. <p>CPU stats and netstat output is global to the machine being connected to. The qdisc and WiFi stats need extra parameters to work. These are <b>qdisc_stats_interfaces</b>, <b>wifi_stats_interfaces</b> and <b>wifi_stats_stations</b>. The two former specify which interfaces to gather statistics from. These are paired with the hostnames, and so must contain the same number of elements (also comma-separated) as the <b>_hosts</b> variables. To specify multiple interfaces on the same host, duplicate the hostname. The <b>wifi_stats_stations</b> parameter specifies MAC addresses of stations to gather statistics for. This list is the same for all hosts, but only stations present in debugfs on each host are actually captured.</p> <p>The qdisc stats gather statistics output from <b>tc -s</b>, while the WiFi stats gather statistics from debugfs. These are gathered by looping in a shell script; however, for better performance, the <b>tc_iterate</b> and <b>wifistats_iterate</b> programmes available in the <b>misc/</b> directory of the source code tarball can be installed. On low-powered systems this can be critical to get correct statistics. The helper programmes are packaged for LEDE/OpenWrt in the <b>flent-tools</b> package.</p> </dd>
</dl><dl> 
<dt><b>ping_hosts</b></dt> 

</dl><dl> 
<dt><b>ping_local_binds</b></dt> 

</dl><dl> 
<dt><b>ping_labels</b></dt> 
<dd>These are used to define one or more extra host names that will receive a ping flow while a test is run. The <b>ping_hosts</b> variable simply specifies hostnames to ping (several can be specified by separating them with commas). The <b>ping_local_binds</b> variable sets local IP address(es) to bind to for the extra ping flows. If specified, it must contain the same number of local addresses as the number of ping hosts. The same local address can be specified multiple times, however. The <b>ping_labels</b> variable is used to label each of the ping flows; if not specified, Flent will create a default label based on the target hostname for each flow.</dd>
</dl><dl> 
<dt><b>voip_host</b></dt> 

</dl><dl> 
<dt><b>voip_local_bind</b></dt> 

</dl><dl> 
<dt><b>voip_control_host</b></dt> 

</dl><dl> 
<dt><b>voip_marking</b></dt> 
<dd>Similar to the ping variants above, these parameters specify a hostname that will receive a VoIP test. However, unlike the ping parameters, only one hostname can be specified for VoIP tests, and that end-host needs to have either D-ITG (and the control server) or the IRTT server running. The marking setting controls which DiffServ marking is applied to the VoIP flow and defaults to no marking being set.</dd>
</dl><dl> 
<dt><b>control_hosts</b></dt> 
<dd>Hostnames to use for the control connections for the <b>rtt_fair*</b> tests. Comma-separated. If specified, it must contain as many hostnames as the number of target hostnames specified for the test.</dd>
</dl><dl> 
<dt><b>markings</b></dt> 

</dl><dl> 
<dt><b>labels</b></dt> 
<dd>Flow markings to use for each of the flows in the <b>rtt_fair*</b> tests. Comma-separated values of markings understood by Netperf (such as &quot;CS0&quot;). Only supports setting the same marking on both the upstream and downstream packets of each flow (so no &quot;CS0,CS0&quot; setting as can be used for Netperf). If not set, defaults to CS0 (best effort). If set, each value corresponds to a flow, and any extra flows will be set to CS0. By default each flow will be labelled according to its marking; to override these labels, use the <b>labels</b> parameter.</dd>
</dl><dl> 
<dt><b>stream_delays</b></dt> 
<dd>Specify a per-stream delay (in seconds) for the different streams started up by a test. Use commas to separate values for the different streams. This can be used to create tests with staggered start times, for example to test TCP flow startup convergence times. What exactly constitutes a stream depends on the test. For example, the rtt_fair* tests considers each hostname a stream, whether or not there is one or two flows going to that host.</dd>
</dl><h2>THE FLENT GUI</h2>
<p>Flent comes equipped with a GUI to browse and plot previously captured datasets. The GUI requires PyQt4; if this is installed, it can be launched with the <b>--gui</b> parameter, or by launching the <b>flent-gui</b> binary. Additionally, if Flent is launched without parameters and without a controlling terminal, the GUI will be launched automatically.</p>
<p>The GUI can be used for interactively plotting previously captured datasets, and makes it easy to compare results from several test runs. It presents a tabbed interface to graphs of data files, allows dynamic configuration of plots, and includes a metadata browser. For each loaded data file, additional data files can be loaded and added to the plot, similar to what happens when specifying multiple input files for plotting on the command line. A checkbox controls whether the added data files are added as separate entries to the plot, or whether they are used for scaling the output (mirroring the <b>--scale-mode</b> ) command line switch.</p>
<p>The GUI also incorporates matplotlib’s interactive browsing toolbar, enabling panning and zooming of the plot area, dynamic configuration of plot and axis parameters and labels and saving the plots to file. The exact dynamic features supported depends on the installed version of matplotlib.</p> <h2>CONFIGURATION FILES</h2> <h3>The RC file</h3>
<p>Some of the command line options can be specified in an rc file. By default, flent looks for this in <b>~/.flentrc</b>, but an alternative location can be specified with the <b>--rcfile</b> command line option.</p>
<p>The rc file allows options to be specified globally, an optionally overridden for specific tests. For an explanation of the options, refer to the annotated example rc file, by default installed to <b>/usr/share/doc/flent/flentrc.example</b>.</p> <h3>Batch Files</h3>
<p>Flent supports reading batch files to automate running several tests and do setup/teardown of test environment etc. This greatly aids reproducibility of tests.</p>
<p>The batch file is parsed as an ini file, and can have three types of sections: batches, commands and args. Each section also has a name; type and name are separated with two colons. 'Batches' are named tests that can be selected from the command line, 'commands' are system commands to be run before or after each test run, and 'args' are used in the looping mechanism (which allows repeating tests multiple times with different parameters).</p>
<p>Variables in sections control the operation of Flent and can be modified in several ways: Sections of the same type can inherit from each other and the variables in an 'arg' section will be interpolated into the batch definition on each iteration of a loop. In addition, variable contents can be substituted into other variables by using the ${varname} syntax. These three operations are resolved in this order (inheritance, arg interpolation and variable substitution).</p>
<p>An annotated example batchfile is distributed with the source code, and is by default installed to <b>/usr/share/doc/flent/batchfile.example</b>.</p> <h2>THE DATA FILE FORMAT</h2>
<p>The aggregated test data is saved in a file called <b>&lt;test_name&gt;-&lt;date&gt;.&lt;title&gt;.flent.gz</b> (the title part is omitted if no title is specified by the <b>-t</b> parameter). This file contains the data points generated during the test, as well as some metadata.</p> <h3>The top-level object keys</h3> <dl> 
<dt><b>version</b></dt> 
<dd>The file format version as an integer.</dd>
</dl><dl> 
<dt><b>x_values</b></dt> 
<dd>An array of the x values for the test data (typically the time values for timeseries data).</dd>
</dl><dl> 
<dt><b>results</b></dt> 
<dd>A JSON object containing the result data series. The keys are the data series names; the value for each key is an array of y values for that data series. The data array has the same length as the <b>x_values</b> array, but there may be missing data points (signified by null values).</dd>
</dl><dl> 
<dt><b>metadata</b></dt> 
<dd>An object containing various data points about the test run. The metadata values are read in as configuration parameters when the data set is loaded in for further processing. Not all tests use all the parameters, but they are saved anyway.</dd>
</dl><dl> 
<dt><b>raw_values</b></dt> 
<dd>An array of objects for each data series. Each element of the array contains the raw values as parsed from the test tool corresponding to that data series.</dd>
</dl><h3>Metadata keys</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>The test name.</dd>
</dl><dl> 
<dt><b>TITLE</b></dt> 
<dd>Any extra title specified by the <b>--title-extra</b> parameter when the test was run.</dd>
</dl><dl> 
<dt><b>HOSTS</b></dt> 
<dd>List of the server hostnames connected to during the test.</dd>
</dl><dl> 
<dt><b>LOCAL_HOST</b></dt> 
<dd>The hostname of the machine that ran the test.</dd>
</dl><dl> 
<dt><b>LENGTH</b></dt> 
<dd>Test length in seconds, as specified by the <b>--length</b> parameter.</dd>
</dl><dl> 
<dt><b>TOTAL_LENGTH</b></dt> 
<dd>Actual data series length, after the test has added time to the <b>LENGTH</b>.</dd>
</dl><dl> 
<dt><b>STEP_SIZE</b></dt> 
<dd>Time step size granularity.</dd>
</dl><dl> 
<dt><b>TIME</b></dt> 
<dd>ISO timestamp of the time the test was initiated.</dd>
</dl><dl> 
<dt><b>NOTE</b></dt> 
<dd>Arbitrary text as entered with the <b>--note</b> switch when the test was run.</dd>
</dl><dl> 
<dt><b>FLENT_VERSION</b></dt> 
<dd>Version of Flent that generated the data file.</dd>
</dl><dl> 
<dt><b>IP_VERSION</b></dt> 
<dd>IP version used to run test (as specified by command line parameters, or auto-detected from <b>getaddrinfo()</b> if unspecified).</dd>
</dl><dl> 
<dt><b>KERNEL_NAME</b></dt> 
<dd>The kernel name as reported by <b>uname -s</b>.</dd>
</dl><dl> 
<dt><b>KERNEL_RELEASE</b></dt> 
<dd>The kernel release as reported by <b>uname -r</b>.</dd>
</dl><dl> 
<dt><b>MODULE_VERSIONS</b></dt> 
<dd>The sha1sum of certain interesting Linux kernel modules, if available. Can be used to match test data to specific code versions, if the kernel build is instrumented to, e.g., set the build ID to a git revision.</dd>
</dl><dl> 
<dt><b>SYSCTLS</b></dt> 
<dd>The values of several networking-related sysctls on the host (if available; Linux only).</dd>
</dl><dl> 
<dt><b>EGRESS_INFO</b></dt> 
<dd>Interface name, qdisc, offload, driver and BQL configuration of the interface used to reach the test target. This requires that the <b>ip</b> binary is present on Linux, but can be extracted from <b>route</b> on BSD. Qdisc information requires the <b>tc</b> binary to be present, and offload information requires <b>ethtool</b>. <p>If the <b>--remote-metadata</b> is used, the extended metadata info is gathered for each of the hostnames specified. This is gathered under the <b>REMOTE_METADATA</b> key in the metadata object, keyed by the hostname values passed to <b>--remote-metadata</b> . Additionally, the <b>REMOTE_METADATA</b> object will contain an object called <b>INGRESS_INFO</b> which is a duplicate of <b>EGRESS_INFO</b>, but with the destination IP exchanged for the source address of the host running flent. The assumption here is that <b>--remote-metadata</b> is used to capture metadata of a router known to be in the test path, in which case <b>INGRESS_INFO</b> will contain information about the reverse path from the router (which is ingress from the point of view of the host running flent). If the host being queried for remote metadata is off the path, the contents of <b>INGRESS_INFO</b> will probably be the same as that of <b>EGRESS_INFO</b> .</p> </dd>
</dl><h3>Extended metadata</h3>
<p>If the <b>--extended-metadata</b> switch is turned on, the following additional values are collected and stored (to the extent they are available from the platform):</p> <dl> 
<dt><b>IP_ADDRS</b></dt> 
<dd>IP addresses assigned to the machine running flent.</dd>
</dl><dl> 
<dt><b>GATEWAYS</b></dt> 
<dd>IP addresses of all detected default gateways on the system, and the interfaces they are reachable through. Only available if the <b>netstat</b> binary is present on the system.</dd>
</dl><dl> 
<dt><b>EGRESS_INFO</b></dt> 
<dd>In the <b>EGRESS_INFO</b> key, the IP address of the next-hop router and the interface MAC address are added if extended metadata is enabled.</dd>
</dl><h2>OUTPUT FORMATS</h2>
<p>The following output formats are currently supported by Flent:</p> <h3>Plot output (<b>-f</b> <b>plot</b> )</h3>
<p>Output test data as one of a series of graphical plots of timeseries data or summarised as a CDF plot. Each test supplies a number of different plots; the list of plots for a given test is output by the <b>--list-plots</b> switch (which must be supplied along with a test name).</p>
<p>The plots are drawn by matplotlib, and can be displayed on the screen interactively (requires a graphical display), or output to a file in svg, pdf, ps and png formats. Using the <b>-o</b> switch turns out file output (the file format is inferred from the file name), while not supplying the switch turns on the interactive plot viewer.</p> <h3>Tabulated output (<b>-f</b> <b>csv</b> and <b>-f</b> <b>org_table</b> )</h3>
<p>These formats output the numeric data in a tabulated format to be consumed by other applications. The <i>csv</i> output format is a comma-separated output that can be imported into e.g. spreadsheets, while <i>org_table</i> outputs a tabulated output in the table format supported by Emacs org mode. The data is output in text format to standard output, or written to a file if invoked with the <b>-o</b> parameter.</p> <h3>Statistics output (<b>-f</b> <b>stats</b> )</h3>
<p>This output format outputs various statistics about the test data, such as total bandwidth consumed, and various statistical measures (min/max/mean/median/std dev/variance) for each data source specified in the relevant test (this can include some data sources not includes on plots). The data is output in text format to standard output, or written to a file if invoked with the <b>-o</b> parameter.</p> <h3>Metadata output (<b>-f</b> <b>metadata</b> )</h3>
<p>This output format outputs the test metadata as pretty-printed JSON (also suitable for human consumption). It is output as a list of objects, where each object corresponds to the metadata of one test. Mostly useful for inspecting metadata of stored data files.</p> <h2>MISC INFO</h2> <h3>Running tests with the D-ITG tool</h3>
<p>This version of flent has experimental support for running and parsing the output of the D-ITG test tool (see &lt;http://traffic.comics.unina.it/software/ITG/&gt;). Flent supports parsing the one-way delay as measured by D-ITG. However, in order to do so, the data needs to be collected at the receiver end, statistics extracted, and the result passed back to flent on the sending side.</p>
<p>To perform this function, flent supports a control server which will listen to XML-RPC requests, spawn an appropriate ITGRecv instance and, after the test is done, parse its output and make it available for flent to retrieve. This control server is available as a Python file that by default is installed in <b>/usr/share/doc/flent/misc</b>. It currently requires a patched version of D-ITG v2.8.1. The patch is also included in the same directory.</p>
<p>Note that the D-ITG server is finicky and not designed with security in mind. For this reason, the control server includes HMAC authentication to only allow authenticated clients to run a test against the server; however there is currently no support for enforcement of this in e.g. firewall rules. Please bear this in mind when running a publicly reachable ITGRecv instance (with or without the control server). Another security issue with the control server is that the Python XML-RPC library by default is vulnerable to XML entity expansion attacks. For this reason, it is highly recommended to install the <b>defusedxml</b> library (available at &lt;https://pypi.python.org/pypi/defusedxml/&gt;) on the host running the control server. The server will try to find the library on startup and refuse to run if it is not available, unless explicitly told otherwise.</p>
<p>Due to the hassle of using D-ITG, it is recommended to install <b>irtt</b> instead and use that for VoIP tests.</p> <h3>Bugs</h3>
<p>Under some conditions (such as severe bufferbloat), the UDP RTT measurements done by netperf can experience packet loss to the extent that the test aborts completely, which can cause missing data points for some measurement series. The --socket-timeout feature can alleviate this, but requires a recent SVN version of netperf to work. Flent tries to detect if netperf supports this option and enables it for the UDP measurements if it does. Using <b>irtt</b> for UDP measurements is a way to alleviate this; Flent will automatically detect the availability of irtt and use it if available.</p>
<p>Probably many other bugs. Please report any found to &lt;https://github.com/tohojo/flent/issues&gt; and include the output of <b>flent</b> <b>--version</b> in the report. A debug log (as obtained with <b>flent</b> <b>--log-file</b> ) is also often useful.</p> <h2>Author</h2>
<p>Toke Høiland-Jørgensen</p> <h2>Copyright</h2>
<p>2012-2024, Toke Høiland-Jørgensen and contributors. Source code is GPLv3. Documentation is CC-BY-SA. Neither license affects any output produced by Flent</p>
