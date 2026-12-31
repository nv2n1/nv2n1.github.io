---
title: "smokeping_config(5)"
name: "smokeping_config"
section: "5"
letter: "s"
url: "/docs/linux/man/5-smokeping_config/"
description: "smokeping_config – Reference for the SmokePing Config File"
---

<p>smokeping_config – Reference for the SmokePing Config File</p> <h2>OVERVIEW</h2>
<p>SmokePing takes its configuration from a single central configuration file. Its location must be hardcoded in the smokeping script and smokeping.cgi.</p>
<p>The contents of this manual is generated directly from the configuration file parser.</p>
<p>The Parser for the Configuration file is written using David Schweikert Config::Grammar module. Read all about it in Config::Grammar.</p>
<p>The Configuration file has a tree-like structure with section headings at various levels. It also contains variable assignments and tables.</p>
<p>Warning: this manual is rather long. See smokeping_examples for simple configuration examples.</p> <h2>REFERENCE</h2> <h3>GENERAL SYNTAX</h3>
<p>The text below describes the general syntax of the SmokePing configuration file. It was copied from the Config::Grammar documentation.</p>
<p>'#' denotes a comment up to the end-of-line, empty lines are allowed and space at the beginning and end of lines is trimmed.</p>
<p>'\' at the end of the line marks a continued line on the next line. A single space will be inserted between the concatenated lines.</p>
<p>'@include filename' is used to include another file.</p>
<p>'@define a some value' will replace all occurrences of 'a' in the following text with 'some value'.</p>
<p>Fields in tables that contain white space can be enclosed in either &quot;'&quot; or &quot;&quot;&quot;. Whitespace can also be escaped with &quot;\&quot;. Quotes inside quotes are allowed but must be escaped with a backslash as well.</p> <h3>SPECIFIC SYNTAX</h3>
<p>The text below describes the specific syntax of the SmokePing configuration file.</p> <h3>*** General *** <i>(mandatory section)</i></h3>
<p>General configuration values valid for the whole SmokePing setup.</p>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>owner</b> <i>(mandatory setting)</i></dt> 
<dd>Name of the person responsible for this smokeping installation.</dd> 
<dt><b>imgcache</b> <i>(mandatory setting)</i></dt> 
<dd>A directory which is visible on your webserver where SmokePing can cache graphs.</dd> 
<dt><b>imgurl</b> <i>(mandatory setting)</i></dt> 
<dd>Either an absolute URL to the <b>imgcache</b> directory or one relative to the directory where you keep the SmokePing cgi.</dd> 
<dt><b>datadir</b> <i>(mandatory setting)</i></dt> 
<dd>The directory where SmokePing can keep its rrd files.</dd> 
<dt><b>dyndir</b></dt> 
<dd>The base directory where SmokePing keeps the files related to the DYNAMIC function. This directory must be writeable by the WWW server. It is also used for temporary storage of slave polling results by the master in the master/slave mode. <p>If this variable is not specified, the value of &quot;datadir&quot; will be used instead.</p> </dd> 
<dt><b>pagedir</b></dt> 
<dd>Directory to store static representations of pages.</dd> 
<dt><b>piddir</b> <i>(mandatory setting)</i></dt> 
<dd>The directory where SmokePing keeps its pid when daemonized.</dd> 
<dt><b>sendmail</b></dt> 
<dd>Path to your sendmail binary. It will be used for sending mails in connection with the support of DYNAMIC addresses.</dd> 
<dt><b>offset</b></dt> 
<dd>If you run many instances of smokeping you may want to prevent them from hitting your network all at the same time. Using the offset parameter you can change the point in time when the probes are run. Offset is specified in % of total interval, or alternatively as 'random'. I recommend to use 'random'. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. The default offset is 'random'.</dd> 
<dt><b>smokemail</b> <i>(mandatory setting)</i></dt> 
<dd>Path to the mail template for DYNAMIC hosts. This mail template must contain keywords of the form <b>&lt;##</b><i>keyword</i><b>##&gt;</b>. There is a sample template included with SmokePing.</dd> 
<dt><b>cgiurl</b> <i>(mandatory setting)</i></dt> 
<dd>Complete URL path of the SmokePing.cgi</dd> 
<dt><b>mailhost</b></dt> 
<dd>Instead of using sendmail, you can specify the name of an smtp server and use perl's Net::SMTP module to send mail (for alerts and DYNAMIC client script). Several comma separated mailhosts can be specified. SmokePing will try one after the other if one does not answer for 5 seconds.</dd> 
<dt><b>mailuser</b></dt> 
<dd>username on mailhost, SmokePing will use this user to send mail (Net::SMTP).</dd> 
<dt><b>mailpass</b></dt> 
<dd>password of username on mailhost, SmokePing will use this password to send mail (Net::SMTP).</dd> 
<dt><b>snpphost</b></dt> 
<dd>If you have a SNPP (Simple Network Pager Protocol) server at hand, you can have alerts sent there too. Use the syntax <b>snpp:someaddress</b> to use a snpp address in any place where you can use a mail address otherwise.</dd> 
<dt><b>contact</b> <i>(mandatory setting)</i></dt> 
<dd>Mail address of the person responsible for this smokeping installation.</dd> 
<dt><b>display_name</b></dt> 
<dd>What should the master host be called when working in master/slave mode. This is used in the overview graph for example.</dd> 
<dt><b>syslogfacility</b></dt> 
<dd>The syslog facility to use, eg. local0...local7. Note: syslog logging is only used if you specify this.</dd> 
<dt><b>syslogpriority</b></dt> 
<dd>The syslog priority to use, eg. debug, notice or info. Default is info.</dd> 
<dt><b>concurrentprobes</b></dt> 
<dd>If you use multiple probes or multiple instances of the same probe and you want them to run concurrently in separate processes, set this to 'yes'. This gives you the possibility to specify probe-specific step and offset parameters (see the 'Probes' section) for each probe and makes the probes unable to block each other in cases of service outages. The default is 'yes', but if you for some reason want the old behaviour you can set this to 'no'.</dd> 
<dt><b>changeprocessnames</b></dt> 
<dd>When using 'concurrentprobes' (see above), this controls whether the probe subprocesses should change their argv string to indicate their probe in the process name. If set to 'yes' (the default), the probe name will be appended to the process name as '[probe]', eg. '/usr/bin/smokeping [FPing]'. If you don't like this behaviour, set this variable to 'no'. If 'concurrentprobes' is not set to 'yes', this variable has no effect. <p>Default value: changeprocessnames = yes</p> </dd> 
<dt><b>tmail</b></dt> 
<dd>Path to your tSmoke HTML mail template file. See the tSmoke documentation for details.</dd> 
<dt><b>changecgiprogramname</b></dt> 
<dd>Usually the Smokeping CGI tries to log any possible errors with an extended program name that includes the IP address of the remote client for easier debugging. If this variable is set to 'no', the program name will not be modified. The only reason you would want this is if you have a very old version of the CGI::Carp module. See the installation document for details. <p>Default value: changecgiprogramname = yes</p> </dd> 
<dt><b>linkstyle</b></dt> 
<dd>How the CGI self-referring links are created. The possible values are</dd>
</dl> <dl> 
<dt>absolute</dt> 
<dd>Full hostname and path derived from the 'cgiurl' variable <p>&lt;a href=&quot;http://hostname/path/smokeping.cgi?foo=bar&quot;&gt;</p> </dd> 
<dt>relative</dt> 
<dd>Only the parameter part is specified <p>&lt;a href=&quot;?foo=bar&quot;&gt;</p> </dd> 
<dt>original</dt> 
<dd>The way the links were generated before Smokeping version 2.0.4: no hostname, only the path <p>&lt;a href=&quot;/path/smokeping.cgi?foo=bar&quot;&gt;</p> </dd>
</dl> <p>The default is &quot;relative&quot;, which hopefully works for everybody.</p>
<p>Default value: linkstyle = relative</p> <dl> 
<dt><b>precreateperms</b></dt> 
<dd>If this variable is set, the Smokeping daemon will create its directory hierarchy under 'dyndir' (the CGI-writable tree) at startup with the specified directory permission bits. The value is interpreted as an octal value, eg. 775 for rwxrwxr-x etc. <p>If unset, the directories will be created dynamically with umask 022.</p> <p>Example: precreateperms = 2755</p> </dd>
</dl> <h3>*** Database *** <i>(mandatory section)</i></h3>
<p>Describes the properties of the round robin database for storing the SmokePing data. Note that it is not possible to edit existing RRDs by changing the entries in the cfg file.</p>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>step</b> <i>(mandatory setting)</i></dt> 
<dd>Duration of the base operation interval of SmokePing in seconds. SmokePing will venture out every <b>step</b> seconds to ping your target hosts. If 'concurrentprobes' is set to 'yes' (see above), this variable can be overridden by each probe. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them.</dd> 
<dt><b>pings</b> <i>(mandatory setting)</i></dt> 
<dd>How many pings should be sent to each target. Suggested: 20 pings. Minimum value: 3 pings. This can be overridden by each probe. Some probes (those derived from basefork.pm, ie. most except the FPing variants) will even let this be overridden target-specifically. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them.</dd>
</dl>
<p>This section also contains a table describing the setup of the SmokePing database. Below are reasonable defaults. Only change them if you know rrdtool and its workings. Each row in the table describes one RRA.</p>

<pre> # cons   xff steps rows
 AVERAGE  0.5   1   1008
 AVERAGE  0.5  12   4320
     MIN  0.5  12   4320
     MAX  0.5  12   4320
 AVERAGE  0.5 144    720
     MAX  0.5 144    720
     MIN  0.5 144    720
</pre>
<dl> 
<dt>column 0</dt> 
<dd>Consolidation method.</dd> 
<dt>column 1</dt> 
<dd>What part of the consolidated intervals must be known to warrant a known entry.</dd> 
<dt>column 2</dt> 
<dd>How many <b>steps</b> to consolidate into for each RRA entry.</dd> 
<dt>column 3</dt> 
<dd>How many <b>rows</b> this RRA should have.</dd>
</dl> <h3>*** Presentation *** <i>(mandatory section)</i></h3>
<p>Defines how the SmokePing data should be presented.</p>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>template</b> <i>(mandatory setting)</i></dt> 
<dd>The webpage template must contain keywords of the form <b>&lt;##</b><i>keyword</i><b>##&gt;</b>. There is a sample template included with SmokePing; use it as the basis for your experiments. Default template contains a pointer to the SmokePing counter and homepage. I would be glad if you would not remove this as it gives me an indication as to how widely used the tool is.</dd> 
<dt><b>charset</b></dt> 
<dd>By default, SmokePing assumes the 'utf-8' character set. If you use something else, this is the place to speak up.</dd> 
<dt><b>htmltitle</b></dt> 
<dd>By default, SmokePing will render the title of the graph in the image, when set to 'yes' the title is inserted in the html page.</dd> 
<dt><b>graphborders</b></dt> 
<dd>By default, SmokePing will render gray border on a light gray background, if set to 'no' borders will be hidden and the background and canvas will be transparent.</dd>
</dl>
<p>The following sections are valid on level 1:</p>
<dl> 
<dt><b>+overview</b> <i>(mandatory section)</i></dt> 
<dd>The Overview section defines how the Overview graphs should look. <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>width</b> <i>(mandatory setting)</i></dt> 
<dd>Width of the Overview Graphs.</dd> 
<dt><b>height</b> <i>(mandatory setting)</i></dt> 
<dd>Height of the Overview Graphs.</dd> 
<dt><b>range</b></dt> 
<dd>How much time should be depicted in the Overview graph. Time must be specified as a number followed by a letter which specifies the unit of time. Known units are: <b>s</b>econds, <b>m</b>inutes, <b>h</b>ours, <b>d</b>days, <b>w</b>eeks, <b>y</b>ears.</dd> 
<dt><b>max_rtt</b></dt> 
<dd>Any roundtrip time larger than this value will be cropped in the overview graph. Units is seconds (for example, 0.800).</dd> 
<dt><b>median_color</b></dt> 
<dd>By default the median line is drawn in red. Override it here with a hex color in the format <i>rrggbb</i>. Note that if you work with slaves, the slaves medians will be drawn in the slave color in the overview graph.</dd> 
<dt><b>strftime</b></dt> 
<dd>Use posix strftime to format the timestamp in the left hand lower corner of the overview graph</dd>
</dl> 
<dl> 
<dt><b>+detail</b> <i>(mandatory section)</i></dt> 
<dd>The following variables can be set in this section:</dd>
</dl> <dl> 
<dt><b>width</b> <i>(mandatory setting)</i></dt> 
<dd>How many pixels wide should detail graphs be</dd> 
<dt><b>height</b> <i>(mandatory setting)</i></dt> 
<dd>How many pixels high should detail graphs be</dd> 
<dt><b>loss_background</b></dt> 
<dd>Should the graphs be shown with a background showing loss data for emphasis (yes/no)? <p>If this option is enabled, uptime data is no longer displayed in the graph background.</p> </dd> 
<dt><b>logarithmic</b></dt> 
<dd>should the graphs be shown in a logarithmic scale (yes/no)</dd> 
<dt><b>unison_tolerance</b></dt> 
<dd>if a graph is more than this factor of the median 'max' it drops out of the unison scaling algorithm. A factor of two would mean that any graph with a max either less than half or more than twice the median 'max' will be dropped from unison scaling</dd> 
<dt><b>max_rtt</b></dt> 
<dd>Any roundtrip time larger than this value will be cropped in the detail graph. Units is seconds (for example, 0.800).</dd> 
<dt><b>strftime</b></dt> 
<dd>Use posix strftime to format the timestamp in the left hand lower corner of the detail graph</dd> 
<dt><b>nodata_color</b></dt> 
<dd>Paint the graph background in a special color when there is no data for this period because smokeping has not been running (#rrggbb)</dd>
</dl> <p>The detailed display can contain several graphs of different resolution. In this table you can specify the resolution of each graph.</p>
<p>Example:</p>

<pre> &quot;Last 3 Hours&quot;    3h
 &quot;Last 30 Hours&quot;   30h
 &quot;Last 10 Days&quot;    10d
 &quot;Last 400 Days&quot;   400d
</pre>
<dl> 
<dt>column 0</dt> 
<dd>Description of the particular resolution.</dd> 
<dt>column 1</dt> 
<dd>How much time should be depicted. The format is the same as for the <b>age</b> parameter of the Overview section.</dd>
</dl> <p>The following sections are valid on level 2:</p>
<dl> 
<dt><b>++loss_colors</b></dt> 
<dd>In the Detail view, the color of the median line depends the amount of lost packets. SmokePing comes with a reasonable default setting, but you may choose to disagree. The table below lets you specify your own coloring. <p>Example:</p>  <pre> Loss Color   Legend
 1    00ff00    &quot;&lt;1&quot;
 3    0000ff    &quot;&lt;3&quot;
 1000 ff0000    &quot;&gt;=3&quot;
    </pre> </dd>
</dl> <dl> 
<dt>column 0</dt> 
<dd>Activate when the number of lost pings is larger or equal to this number</dd> 
<dt>column 1</dt> 
<dd>Color for this range.</dd> 
<dt>column 2</dt> 
<dd>Description for this range.</dd>
</dl> 
<dl> 
<dt><b>++uptime_colors</b></dt> 
<dd>When monitoring a host with DYNAMIC addressing, SmokePing will keep track of how long the machine is able to keep the same IP address. This time is plotted as a color in the graphs background. SmokePing comes with a reasonable default setting, but you may choose to disagree. The table below lets you specify your own coloring <p>Example:</p>  <pre> # Uptime      Color     Legend
 3600          00ff00   &quot;&lt;1h&quot;
 86400         0000ff   &quot;&lt;1d&quot;
 604800        ff0000   &quot;&lt;1w&quot;
 1000000000000 ffff00   &quot;&gt;1w&quot;
    </pre> <p>Uptime is in days!</p> </dd>
</dl> <dl> 
<dt>column 0</dt> 
<dd>Activate when uptime in days is larger of equal to this number</dd> 
<dt>column 1</dt> 
<dd>Color for this uptime range.</dd> 
<dt>column 2</dt> 
<dd>Description for this range.</dd>
</dl>  
<dl> 
<dt><b>+charts</b></dt> 
<dd>The SmokePing Charts feature allow you to have Top X lists created according to various criteria. <p>Each type of Chart must live in its own subsection.</p>  <pre> + charts
 menu = Charts
 title = The most interesting destinations
 ++ median
 sorter = Median(entries=&gt;10)
 title = Sorted by Median Roundtrip Time
 menu = Top Median RTT
 format = Median RTT %e s
    </pre> <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>menu</b> <i>(mandatory setting)</i></dt> 
<dd>Menu entry for the Charts Section.</dd> 
<dt><b>title</b> <i>(mandatory setting)</i></dt> 
<dd>Page title for the Charts Section.</dd>
</dl> <p>The following sections are valid on level 2:</p>
<dl> 
<dt><b>++/[-_0-9a-zA-Z]+/</b></dt> 
<dd>The following variables can be set in this section:</dd>
</dl> <dl> 
<dt><b>menu</b> <i>(mandatory setting)</i></dt> 
<dd>Menu entry</dd> 
<dt><b>title</b> <i>(mandatory setting)</i></dt> 
<dd>Page title</dd> 
<dt><b>sorter</b> <i>(mandatory setting)</i></dt> 
<dd>sorter for this charts sections</dd> 
<dt><b>format</b></dt> 
<dd>sprintf format string to format current value</dd>
</dl>  
<dl> 
<dt><b>+multihost</b></dt> 
<dd>Settings for the multihost graphs. At the moment this is only used for the color setting. Check the documentation on the host property of the target section for more. <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>colors</b></dt> 
<dd>Space separated list of colors for multihost graphs <p>Example: colors = ff0000 00ff00 0000ff</p> </dd>
</dl> 
<dl> 
<dt><b>+hierarchies</b></dt> 
<dd>Provide an alternative presentation hierarchy for your smokeping data. After setting up a hierarchy in this section. You can use it in each target's parent property. A drop-down menu in the smokeping website lets the user switch presentation hierarchy. <p>The following sections are valid on level 2:</p> </dd>
</dl> <dl> 
<dt><b>++/[-_0-9a-zA-Z]+/</b></dt> 
<dd>Identifier of the hierarchies. Use this as prefix in the targets parent property <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>title</b> <i>(mandatory setting)</i></dt> 
<dd>Title for this hierarchy</dd>
</dl>   <h3>*** Probes *** <i>(mandatory section)</i></h3>
<p>The Probes Section configures Probe modules. Probe modules integrate an external ping command into SmokePing. Check the documentation of each module for more information about it.</p>
<p>The following sections are valid on level 1:</p>
<dl> 
<dt><b>+/[-_0-9a-zA-Z]+/</b></dt> 
<dd>Each module can take specific configuration information from this area. The jumble of letters above is a regular expression defining legal module names. <p>See the documentation of each module for details about its variables.</p> <p>The grammar of this section is <i>dynamically</i> modified based on its name.</p> <p>The following sections are valid on level 2:</p> </dd>
</dl> <dl> 
<dt><b>++/[-_0-9a-zA-Z]+/</b></dt> 
<dd>You can define multiple instances of the same probe with subsections. These instances can have different values for their variables, so you can eg. have one instance of the FPing probe with packet size 1000 and step 300 and another instance with packet size 64 and step 30. The name of the subsection determines what the probe will be called, so you can write descriptive names for the probes. <p>If there are any subsections defined, the main section for this probe will just provide default parameter values for the probe instances, ie. it will not become a probe instance itself.</p> <p>The example above would be written like this:</p>  <pre> *** Probes ***
 + FPing
 # this value is common for the two subprobes
 binary = /usr/bin/fping 
 ++ FPingLarge
 packetsize = 1000
 step = 300
 ++ FPingSmall
 packetsize = 64
 step = 30
    </pre> </dd>
</dl> <p>Dynamical grammar changes for example instances of this section:</p>
<dl> 
<dt><b>AnotherCurl</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/curl</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>agent</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extrare</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: extrare = / /</p> </dd> 
<dt><b>follow_redirects</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: follow_redirects = no</p> </dd> 
<dt><b>include_redirects</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: include_redirects = no</p> </dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>interface</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ssl2</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 10</p> </dd> 
<dt><b>urlformat</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>write_out</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/curl</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>agent</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extrare</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: extrare = / /</p> </dd> 
<dt><b>follow_redirects</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: follow_redirects = no</p> </dd> 
<dt><b>include_redirects</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: include_redirects = no</p> </dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>interface</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ssl2</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 10</p> </dd> 
<dt><b>urlformat</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>write_out</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;AnotherCurl&quot;.)</p> <dl> 
<dt><b>AnotherDNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>authoritative</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>expect_text</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: ipversion = 4</p> </dd> 
<dt><b>lookup</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>mininterval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: mininterval = 0.5</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: port = 53</p> </dd> 
<dt><b>protocol</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: protocol = udp</p> </dd> 
<dt><b>recordtype</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: recordtype = A</p> </dd> 
<dt><b>require_answers</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>require_noerror</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>require_nxdomain</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>authoritative</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>expect_text</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: ipversion = 4</p> </dd> 
<dt><b>lookup</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>mininterval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: mininterval = 0.5</p> </dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: port = 53</p> </dd> 
<dt><b>protocol</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: protocol = udp</p> </dd> 
<dt><b>recordtype</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: recordtype = A</p> </dd> 
<dt><b>require_answers</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>require_noerror</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>require_nxdomain</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;AnotherDNS&quot;.)</p> <dl> 
<dt><b>AnotherSSH</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>greeting</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: greeting = SSH-Latency-Measurement-Sorry-for-this-logmessage</p> </dd> 
<dt><b>interval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: interval = established</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: mininterval = 0.5</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: port = 22</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>greeting</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: greeting = SSH-Latency-Measurement-Sorry-for-this-logmessage</p> </dd> 
<dt><b>interval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: interval = established</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: mininterval = 0.5</p> </dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: port = 22</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;AnotherSSH&quot;.)</p> <dl> 
<dt><b>CiscoRTTMonDNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ioshost</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>name</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 15</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ioshost</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iosint</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>name</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 15</p> </dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;CiscoRTTMonDNS&quot;.)</p> <dl> 
<dt><b>CiscoRTTMonEchoICMP</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ioshost</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>packetsize</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: packetsize = 56</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 15</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>vrf</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ioshost</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iosint</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>packetsize</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: packetsize = 56</p> </dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 15</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>vrf</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;CiscoRTTMonEchoICMP&quot;.)</p> <dl> 
<dt><b>CiscoRTTMonTcpConnect</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ioshost</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: port = 80</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 15</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ioshost</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iosint</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: port = 80</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 15</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;CiscoRTTMonTcpConnect&quot;.)</p> <dl> 
<dt><b>Curl</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/curl</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>agent</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>expect</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extrare</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: extrare = / /</p> </dd> 
<dt><b>follow_redirects</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: follow_redirects = no</p> </dd> 
<dt><b>include_redirects</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: include_redirects = no</p> </dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>interface</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>require_zero_status</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: require_zero_status = no</p> </dd> 
<dt><b>ssl2</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 10</p> </dd> 
<dt><b>urlformat</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/curl</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>agent</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>expect</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extrare</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: extrare = / /</p> </dd> 
<dt><b>follow_redirects</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: follow_redirects = no</p> </dd> 
<dt><b>include_redirects</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: include_redirects = no</p> </dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>interface</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>require_zero_status</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: require_zero_status = no</p> </dd> 
<dt><b>ssl2</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 10</p> </dd> 
<dt><b>urlformat</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;Curl&quot;.)</p> <dl> 
<dt><b>DNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>lookup</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>server</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>lookup</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>server</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;DNS&quot;.)</p> <dl> 
<dt><b>DismanPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>Default value: pings = 15</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ownerindex</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>packetsize</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: packetsize = 56</p> </dd> 
<dt><b>pinghost</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pingsrc</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: pings = 15</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ownerindex</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>packetsize</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: packetsize = 56</p> </dd> 
<dt><b>pinghost</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pingsrc</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;DismanPing&quot;.)</p> <dl> 
<dt><b>EchoPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>fill</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>size</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>udp</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>fill</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>size</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>udp</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPing&quot;.)</p> <dl> 
<dt><b>EchoPingChargen</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>fill</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>size</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>fill</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>size</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingChargen&quot;.)</p> <dl> 
<dt><b>EchoPingDNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>dns_request</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>dns_tcp</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>dns_type</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: dns_type = A</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>plugin</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: plugin = dns</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>dns_request</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>dns_tcp</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>dns_type</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: dns_type = A</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>plugin</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: plugin = dns</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingDNS&quot;.)</p> <dl> 
<dt><b>EchoPingDiscard</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>fill</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>size</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>udp</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>fill</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>size</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>udp</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingDiscard&quot;.)</p> <dl> 
<dt><b>EchoPingHttp</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>accept_redirects</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ignore_cache</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>revalidate_data</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 10</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>url</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: url = /</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>accept_redirects</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ignore_cache</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>revalidate_data</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 10</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>url</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: url = /</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingHttp&quot;.)</p> <dl> 
<dt><b>EchoPingHttps</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>accept_redirects</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ignore_cache</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>prot</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: prot = 443</p> </dd> 
<dt><b>revalidate_data</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 10</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>url</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: url = /</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>accept_redirects</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ignore_cache</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>prot</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: prot = 443</p> </dd> 
<dt><b>revalidate_data</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 10</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>url</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: url = /</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingHttps&quot;.)</p> <dl> 
<dt><b>EchoPingIcp</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>url</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>url</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingIcp&quot;.)</p> <dl> 
<dt><b>EchoPingLDAP</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ldap_base</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ldap_request</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ldap_scope</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>plugin</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: plugin = ldap</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ldap_base</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ldap_request</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ldap_scope</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>plugin</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: plugin = ldap</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingLDAP&quot;.)</p> <dl> 
<dt><b>EchoPingPlugin</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>plugin</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>plugin</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pluginargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingPlugin&quot;.)</p> <dl> 
<dt><b>EchoPingSmtp</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingSmtp&quot;.)</p> <dl> 
<dt><b>EchoPingWhois</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraopts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>plugin</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: plugin = whois</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>priority</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>waittime</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>whois_request</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/echoping</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraopts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>plugin</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: plugin = whois</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>waittime</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>whois_request</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;EchoPingWhois&quot;.)</p> <dl> 
<dt><b>FPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>blazemode</b></dt> 
<dd>see above</dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above</dd> 
<dt><b>interface</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>protocol</b></dt> 
<dd>see above</dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>usestdout</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>blazemode</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interface</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>protocol</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>usestdout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;FPing&quot;.)</p> <dl> 
<dt><b>FPing6</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>blazemode</b></dt> 
<dd>see above</dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above</dd> 
<dt><b>interface</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>protocol</b></dt> 
<dd>see above <p>Default value: protocol = 6</p> </dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>usestdout</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>blazemode</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interface</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>protocol</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: protocol = 6</p> </dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>usestdout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;FPing6&quot;.)</p> <dl> 
<dt><b>FPingContinuous</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above</dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>usestdout</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>usestdout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;FPingContinuous&quot;.)</p> <dl> 
<dt><b>FTPtransfer</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>destfile</b></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>min_interval</b></dt> 
<dd>see above <p>Default value: min_interval = 1</p> </dd> 
<dt><b>mode</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above</dd> 
<dt><b>srcfile</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>localaddr</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>passive</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>password</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b> <i>(mandatory setting)</i></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>username</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>destfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>min_interval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: min_interval = 1</p> </dd> 
<dt><b>mode</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>srcfile</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>localaddr</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>passive</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>password</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b> <i>(mandatory setting)</i></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>username</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;FTPtransfer&quot;.)</p> <dl> 
<dt><b>IOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>Default value: packetsize = 56</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>ioshost</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>iosuser</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: packetsize = 56</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>ioshost</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iosint</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iosuser</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;IOSPing&quot;.)</p> <dl> 
<dt><b>IRTT</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>Default value: binary = /usr/bin/irtt</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>tmpdir</b></dt> 
<dd>see above <p>Default value: tmpdir = /tmp/smokeping-irtt</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>dscp</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>extraargs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>fill</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>hmac</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>interval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: interval = 1</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>length</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>localaddr</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>metric</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: metric = rtt</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>readfrom</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>readfrompollinterval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: readfrompollinterval = 5</p> </dd> 
<dt><b>serverfill</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>sleep</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>writeto</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/irtt</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>tmpdir</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: tmpdir = /tmp/smokeping-irtt</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>dscp</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>extraargs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>fill</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>hmac</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>interval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: interval = 1</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>length</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>localaddr</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>metric</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: metric = rtt</p> </dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>readfrom</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>readfrompollinterval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: readfrompollinterval = 5</p> </dd> 
<dt><b>serverfill</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>sleep</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>writeto</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;IRTT&quot;.)</p> <dl> 
<dt><b>LDAP</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>attrs</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>base</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>binddn</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>filter</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: mininterval = 1</p> </dd> 
<dt><b>password</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>scheme</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: scheme = ldap</p> </dd> 
<dt><b>scope</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: scope = sub</p> </dd> 
<dt><b>start_tls</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>verify</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: verify = require</p> </dd> 
<dt><b>version</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>attrs</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>base</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>binddn</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>filter</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>mininterval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: mininterval = 1</p> </dd> 
<dt><b>password</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>scheme</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: scheme = ldap</p> </dd> 
<dt><b>scope</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: scope = sub</p> </dd> 
<dt><b>start_tls</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>verify</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: verify = require</p> </dd> 
<dt><b>version</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;LDAP&quot;.)</p> <dl> 
<dt><b>NFSping</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>blazemode</b></dt> 
<dd>see above</dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>tcp</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>blazemode</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tcp</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;NFSping&quot;.)</p> <dl> 
<dt><b>OpenSSHEOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>Default value: packetsize = 100</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>eospass</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>eosuser</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>psource</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>source</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>unpriv</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: packetsize = 100</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>eospass</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>eosuser</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>psource</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>source</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>unpriv</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;OpenSSHEOSPing&quot;.)</p> <dl> 
<dt><b>OpenSSHJunOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>Default value: packetsize = 100</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>junospass</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>junosuser</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>psource</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>source</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: packetsize = 100</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>junospass</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>junosuser</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>psource</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>source</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;OpenSSHJunOSPing&quot;.)</p> <dl> 
<dt><b>Qstat</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>game</b></dt> 
<dd>see above <p>Default value: game = q3s</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>Default value: mininterval = 0.5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above</dd> 
<dt><b>sourceport</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>game</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: game = q3s</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: mininterval = 0.5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sourceport</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;Qstat&quot;.)</p> <dl> 
<dt><b>Radius</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above</dd> 
<dt><b>secretfile</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>allowreject</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>mininterval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: mininterval = 1</p> </dd> 
<dt><b>nas_ip_address</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>password</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>secret</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>username</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>secretfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>allowreject</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>mininterval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: mininterval = 1</p> </dd> 
<dt><b>nas_ip_address</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>password</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>secret</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>username</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;Radius&quot;.)</p> <dl> 
<dt><b>RemoteFPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>blazemode</b></dt> 
<dd>see above</dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above</dd> 
<dt><b>interface</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>protocol</b></dt> 
<dd>see above</dd> 
<dt><b>rbinary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>rhost</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>rport</b></dt> 
<dd>see above</dd> 
<dt><b>ruser</b></dt> 
<dd>see above</dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>usestdout</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>blazemode</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>hostinterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interface</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: mininterval = 0.01</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>protocol</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>rbinary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>rhost</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>rport</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ruser</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sourceaddress</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>usestdout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;RemoteFPing&quot;.)</p> <dl> 
<dt><b>SSH</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>keytype</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: keytype = rsa</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: port = 22</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>keytype</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: keytype = rsa</p> </dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: port = 22</p> </dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;SSH&quot;.)</p> <dl> 
<dt><b>SendEmail</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>bodysize</b></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>from</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>subject</b></dt> 
<dd>see above <p>Default value: subject = Test</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>to</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: port = 25</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>bodysize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>from</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>subject</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: subject = Test</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>to</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: port = 25</p> </dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;SendEmail&quot;.)</p> <dl> 
<dt><b>SipSak</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>Default value: binary = /usr/bin/sipsak</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>keep_second</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>params</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>sipsak_timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: sipsak_timeout = 2</p> </dd> 
<dt><b>user</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: binary = /usr/bin/sipsak</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>keep_second</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>params</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>sipsak_timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: sipsak_timeout = 2</p> </dd> 
<dt><b>user</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;SipSak&quot;.)</p> <dl> 
<dt><b>TCPPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;TCPPing&quot;.)</p> <dl> 
<dt><b>TacacsPlus</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above</dd> 
<dt><b>secretfile</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>authtype</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: authtype = ASCII</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: mininterval = 1</p> </dd> 
<dt><b>password</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>port</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: port = 49</p> </dd> 
<dt><b>secret</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 5</p> </dd> 
<dt><b>username</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>passwordfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>secretfile</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>authtype</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: authtype = ASCII</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: mininterval = 1</p> </dd> 
<dt><b>password</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>port</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: port = 49</p> </dd> 
<dt><b>secret</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 5</p> </dd> 
<dt><b>username</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;TacacsPlus&quot;.)</p> <dl> 
<dt><b>TelnetIOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>Default value: packetsize = 56</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>iospass</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>iosuser</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>psource</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>source</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>vrf</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: packetsize = 56</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iospass</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>iosuser</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>psource</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>source</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>vrf</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;TelnetIOSPing&quot;.)</p> <dl> 
<dt><b>TelnetJunOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>Default value: packetsize = 100</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>junospass</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>junosuser</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>psource</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>source</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: packetsize = 100</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>junospass</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>junosuser</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>psource</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>source</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;TelnetJunOSPing&quot;.)</p> <dl> 
<dt><b>TraceroutePing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above</dd> 
<dt><b>binaryv6</b></dt> 
<dd>see above</dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>desthost</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>host</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>maxttl</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>minttl</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>wait</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>binary</b> <i>(mandatory setting)</i></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>binaryv6</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: timeout = 5</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>desthost</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>host</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>maxttl</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>minttl</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>wait</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;TraceroutePing&quot;.)</p> <dl> 
<dt><b>WebProxyFilter</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>Default value: forks = 5</p> </dd> 
<dt><b>maxsize</b></dt> 
<dd>see above <p>Default value: maxsize = 2000</p> </dd> 
<dt><b>min_interval</b></dt> 
<dd>see above <p>Default value: min_interval = 1</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above</dd> 
<dt><b>step</b></dt> 
<dd>see above</dd> 
<dt><b>useragent</b></dt> 
<dd>see above <p>Default value: useragent = SmokePing/2.x (WebProxyFilter Probe)</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>deny_re</b> <i>(mandatory setting)</i></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>more_hosts</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>pings</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.)</dd> 
<dt><b>timeout</b></dt> 
<dd>(This variable can be overridden target-specifically in the Targets section.) <p>Default value: timeout = 2</p> </dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>forks</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: forks = 5</p> </dd> 
<dt><b>maxsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: maxsize = 2000</p> </dd> 
<dt><b>min_interval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: min_interval = 1</p> </dd> 
<dt><b>offset</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>step</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>useragent</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: useragent = SmokePing/2.x (WebProxyFilter Probe)</p> </dd> 
<dt><b>/^influx_.+/</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>deny_re</b> <i>(mandatory setting)</i></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>more_hosts</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>pings</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>timeout</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: timeout = 2</p> </dd>
</dl>  <p>(End of dynamical grammar changes for example instance &quot;WebProxyFilter&quot;.)</p> <p>(End of dynamical grammar changes for example instances of section &quot;/[-_0-9a-zA-Z]+/&quot;.)</p> <h3>*** Targets *** <i>(mandatory section)</i></h3>
<p>The Target Section defines the actual work of SmokePing. It contains a hierarchical list of hosts which mark the endpoints of the network connections the system should monitor. Each section can contain one host as well as other sections. By adding slaves you can measure the connection to an endpoint from multiple locations.</p>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>probe</b> <i>(mandatory setting)</i></dt> 
<dd>The name of the probe module to be used for this host. The value of this variable gets propagated <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>menu</b> <i>(mandatory setting)</i></dt> 
<dd>Menu entry for this section. If not set this will be set to the hostname.</dd> 
<dt><b>title</b> <i>(mandatory setting)</i></dt> 
<dd>Title of the page when it is displayed. This will be set to the hostname if left empty.</dd> 
<dt><b>remark</b></dt> 
<dd>An optional remark on the current section. It gets displayed on the webpage.</dd> 
<dt><b>alerts</b></dt> 
<dd>A comma separated list of alerts to check for this target. The alerts have to be setup in the Alerts section. Alerts are inherited by child nodes. Use an empty alerts definition to remove inherited alerts from the current target and its children.</dd> 
<dt><b>slaves</b></dt> 
<dd>List of slave servers. It gets inherited by all targets.</dd> 
<dt><b>menuextra</b></dt> 
<dd>HTML String to be added to the end of each menu entry. The &quot;{HOST}&quot; entry will be replaced by the host property of the relevant section. The &quot;{CLASS}&quot; entry will be replaced by the same class as the other tags in the manu line.</dd> 
<dt><b>parents</b></dt> 

</dl>
<p>The following sections are valid on level 1:</p>
<dl> 
<dt><b>+/[-_0-9a-zA-Z]+/</b></dt> 
<dd>Each target section can contain information about a host to monitor as well as further target sections. Most variables have already been described above. The expression above defines legal names for target sections. <p>This section is <i>recursive</i>: it can contain subsection(s) with the same syntax.</p> <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>probe</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>This variable <i>dynamically</i> modifies the grammar based on its value.</p> </dd> 
<dt><b>menu</b></dt> 
 
<dt><b>title</b></dt> 
 
<dt><b>alerts</b></dt> 
<dd>Comma separated list of alert names <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>note</b></dt> 
<dd>Some information about this entry which does NOT get displayed on the web.</dd> 
<dt><b>email</b></dt> 
<dd>This is the contact address for the owner of the current host. In connection with the <b>DYNAMIC</b> hosts, the address will be used for sending the belowmentioned script.</dd> 
<dt><b>host</b></dt> 
<dd>There are three types of &quot;hosts&quot; in smokeping.</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The 'hostname' is a name of a host you want to target from smokeping</dd> 
<dt>2.</dt> 
<dd>The string <b>DYNAMIC</b>. Is for machines that have a dynamic IP address. These boxes are required to regularly contact the SmokePing server to confirm their IP address. <br/> When starting SmokePing with the commandline argument <b>--email</b> it will add a secret password to each of the <b>DYNAMIC</b> host lines and send a script to the owner of each host. This script must be started periodically (cron) on the host in question to let smokeping know where the host is currently located. If the target machine supports SNMP SmokePing will also query the hosts sysContact, sysName and sysLocation properties to make sure it is still the same host.</dd> 
<dt>3.</dt> 
<dd>A space separated list of 'target-path' entries (multihost target). All targets mentioned in this list will be displayed in one graph. Note that the graph will look different from the normal smokeping graphs. The syntax for multihost targets is as follows:  <pre> host = /world/town/host1 /world/town2/host33 /world/town2/host1~slave
    </pre> </dd>
</dl> 
<dl> 
<dt><b>remark</b></dt> 
 
<dt><b>rawlog</b></dt> 
<dd>Log the raw data, gathered for this target, in tab separated format, to a file with the same basename as the corresponding RRD file. Use posix strftime to format the timestamp to be put into the file name. The filename is built like this:  <pre> basename.strftime.csv
    </pre> <p>Example:</p>  <pre> rawlog=%Y-%m-%d
    </pre> <p>this would create a new logfile every day with a name like this:</p>  <pre> targethost.2004-05-03.csv
    </pre> </dd> 
<dt><b>alertee</b></dt> 
<dd>If you want to have alerts for this target and all targets below it go to a particular address on top of the address already specified in the alert, you can add it here. This can be a comma separated list of items. <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>slaves</b></dt> 
<dd>The slave names must match the slaves you have setup in the slaves section. <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>menuextra</b></dt> 
<dd>HTML String to be added to the end of each menu entry. The following tags will be replaced:  <pre>  {HOST}     -&gt; #$hostname
  {HOSTNAME} -&gt; $hostname
  {CLASS}    -&gt; same class as the other tags in the menu line
  {HASH}     -&gt; #
    </pre> <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>parents</b></dt> 
<dd>After setting up a hierarchy in the Presentation section of the configuration file you can use this property to assign an entry to alternate hierarchies. The format for parent entries is.  <pre> hierarchyA:/Node1/Node2 hierarchyB:/Node3
    </pre> <p>The entries from all parent properties together will build a new tree for each hierarchy. With this method it is possible to make a single target show up multiple times in a tree. If you think this is a good thing, go ahead, nothing is stopping you. Since you do not only define the parent but the full path of the parent node, circular dependencies are not possible.</p> </dd> 
<dt><b>hide</b></dt> 
<dd>Set the hide property to 'yes' to hide this host from the navigation menu and from search results. Note that if you set the hide property on a non leaf entry all subordinate entries will also disappear in the menu structure. If you know a direct link to a page it is still accessible. Pages which are hidden from the menu due to a parent being hidden will still show up in search results and in alternate hierarchies where they are below a non hidden parent. <p>Default value: hide = no</p> </dd> 
<dt><b>nomasterpoll</b></dt> 
<dd>Use this in a master/slave setup where the master must not poll a particular target. The master will now skip this entry in its polling cycle. Note that if you set the hide property on a non leaf entry all subordinate entries will also disappear in the menu structure. You can still access them via direct link or via an alternate hierarchy. <p>If you have no master/slave setup this will have a similar effect to the hide property, except that the menu entry will still show up, but will not contain any graphs.</p> <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> <p>Default value: nomasterpoll = no</p> </dd>
</dl> <p>The following sections are valid on level 2:</p>
<dl> 
<dt><b>++/[-_0-9a-zA-Z]+/</b></dt> 
<dd>This section is <i>recursive</i>: it can contain subsection(s) with the same syntax.</dd>
</dl> 
<p>Dynamical grammar changes for example values of variable &quot;probe&quot;:</p>
<dl> 
<dt><b>AnotherCurl</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>agent</b></dt> 
<dd>see above</dd> 
<dt><b>extraargs</b></dt> 
<dd>see above</dd> 
<dt><b>extrare</b></dt> 
<dd>see above</dd> 
<dt><b>follow_redirects</b></dt> 
<dd>see above</dd> 
<dt><b>include_redirects</b></dt> 
<dd>see above</dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>see above</dd> 
<dt><b>interface</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>ssl2</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>urlformat</b></dt> 
<dd>see above</dd> 
<dt><b>write_out</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>agent</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extrare</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>follow_redirects</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>include_redirects</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interface</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ssl2</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>urlformat</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>write_out</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;AnotherCurl&quot;.)</p> <dl> 
<dt><b>AnotherDNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>authoritative</b></dt> 
<dd>see above</dd> 
<dt><b>expect_text</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>lookup</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>protocol</b></dt> 
<dd>see above</dd> 
<dt><b>recordtype</b></dt> 
<dd>see above</dd> 
<dt><b>require_answers</b></dt> 
<dd>see above</dd> 
<dt><b>require_noerror</b></dt> 
<dd>see above</dd> 
<dt><b>require_nxdomain</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>authoritative</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>expect_text</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>lookup</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>protocol</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>recordtype</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>require_answers</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>require_noerror</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>require_nxdomain</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;AnotherDNS&quot;.)</p> <dl> 
<dt><b>AnotherSSH</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>greeting</b></dt> 
<dd>see above</dd> 
<dt><b>interval</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>greeting</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;AnotherSSH&quot;.)</p> <dl> 
<dt><b>CiscoRTTMonDNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>ioshost</b></dt> 
<dd>see above</dd> 
<dt><b>iosint</b></dt> 
<dd>see above</dd> 
<dt><b>name</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ioshost</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>name</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;CiscoRTTMonDNS&quot;.)</p> <dl> 
<dt><b>CiscoRTTMonEchoICMP</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>ioshost</b></dt> 
<dd>see above</dd> 
<dt><b>iosint</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>vrf</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ioshost</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>vrf</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;CiscoRTTMonEchoICMP&quot;.)</p> <dl> 
<dt><b>CiscoRTTMonTcpConnect</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>ioshost</b></dt> 
<dd>see above</dd> 
<dt><b>iosint</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ioshost</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;CiscoRTTMonTcpConnect&quot;.)</p> <dl> 
<dt><b>Curl</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>agent</b></dt> 
<dd>see above</dd> 
<dt><b>expect</b></dt> 
<dd>see above</dd> 
<dt><b>extraargs</b></dt> 
<dd>see above</dd> 
<dt><b>extrare</b></dt> 
<dd>see above</dd> 
<dt><b>follow_redirects</b></dt> 
<dd>see above</dd> 
<dt><b>include_redirects</b></dt> 
<dd>see above</dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>see above</dd> 
<dt><b>interface</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>require_zero_status</b></dt> 
<dd>see above</dd> 
<dt><b>ssl2</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>urlformat</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>agent</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>expect</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extrare</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>follow_redirects</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>include_redirects</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>insecure_ssl</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interface</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>require_zero_status</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ssl2</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>urlformat</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;Curl&quot;.)</p> <dl> 
<dt><b>DNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>lookup</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>server</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>lookup</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>server</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;DNS&quot;.)</p> <dl> 
<dt><b>DismanPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>ownerindex</b></dt> 
<dd>see above</dd> 
<dt><b>packetsize</b></dt> 
<dd>see above</dd> 
<dt><b>pinghost</b></dt> 
<dd>see above</dd> 
<dt><b>pingsrc</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ownerindex</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>packetsize</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pinghost</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pingsrc</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;DismanPing&quot;.)</p> <dl> 
<dt><b>EchoPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>fill</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>size</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>udp</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>fill</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>size</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>udp</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPing&quot;.)</p> <dl> 
<dt><b>EchoPingChargen</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>fill</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>size</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>fill</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>size</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingChargen&quot;.)</p> <dl> 
<dt><b>EchoPingDNS</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>dns_request</b></dt> 
<dd>see above</dd> 
<dt><b>dns_tcp</b></dt> 
<dd>see above</dd> 
<dt><b>dns_type</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>plugin</b></dt> 
<dd>see above</dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>dns_request</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>dns_tcp</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>dns_type</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>plugin</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingDNS&quot;.)</p> <dl> 
<dt><b>EchoPingDiscard</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>fill</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>size</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>udp</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>fill</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>size</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>udp</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingDiscard&quot;.)</p> <dl> 
<dt><b>EchoPingHttp</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>accept_redirects</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ignore_cache</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>revalidate_data</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>url</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>accept_redirects</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ignore_cache</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>revalidate_data</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>url</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingHttp&quot;.)</p> <dl> 
<dt><b>EchoPingHttps</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>accept_redirects</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ignore_cache</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>prot</b></dt> 
<dd>see above</dd> 
<dt><b>revalidate_data</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>url</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>accept_redirects</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ignore_cache</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>prot</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>revalidate_data</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>url</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingHttps&quot;.)</p> <dl> 
<dt><b>EchoPingIcp</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>url</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>url</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingIcp&quot;.)</p> <dl> 
<dt><b>EchoPingLDAP</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>ldap_base</b></dt> 
<dd>see above</dd> 
<dt><b>ldap_request</b></dt> 
<dd>see above</dd> 
<dt><b>ldap_scope</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>plugin</b></dt> 
<dd>see above</dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ldap_base</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ldap_request</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ldap_scope</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>plugin</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingLDAP&quot;.)</p> <dl> 
<dt><b>EchoPingPlugin</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>plugin</b></dt> 
<dd>see above</dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>plugin</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingPlugin&quot;.)</p> <dl> 
<dt><b>EchoPingSmtp</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingSmtp&quot;.)</p> <dl> 
<dt><b>EchoPingWhois</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>extraopts</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>plugin</b></dt> 
<dd>see above</dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above</dd> 
<dt><b>priority</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>tos</b></dt> 
<dd>see above</dd> 
<dt><b>waittime</b></dt> 
<dd>see above</dd> 
<dt><b>whois_request</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraopts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>plugin</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pluginargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>priority</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>waittime</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>whois_request</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;EchoPingWhois&quot;.)</p> <dl> 
<dt><b>FPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;FPing&quot;.)</p> <dl> 
<dt><b>FPing6</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;FPing6&quot;.)</p> <dl> 
<dt><b>FPingContinuous</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;FPingContinuous&quot;.)</p> <dl> 
<dt><b>FTPtransfer</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>localaddr</b></dt> 
<dd>see above</dd> 
<dt><b>passive</b></dt> 
<dd>see above</dd> 
<dt><b>password</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>username</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>localaddr</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>passive</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>password</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>username</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;FTPtransfer&quot;.)</p> <dl> 
<dt><b>IOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>ioshost</b></dt> 
<dd>see above</dd> 
<dt><b>iosint</b></dt> 
<dd>see above</dd> 
<dt><b>iosuser</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ioshost</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iosint</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iosuser</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;IOSPing&quot;.)</p> <dl> 
<dt><b>IRTT</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>dscp</b></dt> 
<dd>see above</dd> 
<dt><b>extraargs</b></dt> 
<dd>see above</dd> 
<dt><b>fill</b></dt> 
<dd>see above</dd> 
<dt><b>hmac</b></dt> 
<dd>see above</dd> 
<dt><b>interval</b></dt> 
<dd>see above</dd> 
<dt><b>ipversion</b></dt> 
<dd>see above</dd> 
<dt><b>length</b></dt> 
<dd>see above</dd> 
<dt><b>localaddr</b></dt> 
<dd>see above</dd> 
<dt><b>metric</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>readfrom</b></dt> 
<dd>see above</dd> 
<dt><b>readfrompollinterval</b></dt> 
<dd>see above</dd> 
<dt><b>serverfill</b></dt> 
<dd>see above</dd> 
<dt><b>sleep</b></dt> 
<dd>see above</dd> 
<dt><b>writeto</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>dscp</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>extraargs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>fill</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>hmac</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>interval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>ipversion</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>length</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>localaddr</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>metric</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>readfrom</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>readfrompollinterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>serverfill</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sleep</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>writeto</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;IRTT&quot;.)</p> <dl> 
<dt><b>LDAP</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>attrs</b></dt> 
<dd>see above</dd> 
<dt><b>base</b></dt> 
<dd>see above</dd> 
<dt><b>binddn</b></dt> 
<dd>see above</dd> 
<dt><b>filter</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above</dd> 
<dt><b>password</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>scheme</b></dt> 
<dd>see above</dd> 
<dt><b>scope</b></dt> 
<dd>see above</dd> 
<dt><b>start_tls</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>verify</b></dt> 
<dd>see above</dd> 
<dt><b>version</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>attrs</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>base</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>binddn</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>filter</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>password</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>scheme</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>scope</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>start_tls</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>verify</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>version</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;LDAP&quot;.)</p> <dl> 
<dt><b>NFSping</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;NFSping&quot;.)</p> <dl> 
<dt><b>OpenSSHEOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>eospass</b></dt> 
<dd>see above</dd> 
<dt><b>eosuser</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>psource</b></dt> 
<dd>see above</dd> 
<dt><b>source</b></dt> 
<dd>see above</dd> 
<dt><b>unpriv</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>eospass</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>eosuser</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>psource</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>source</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>unpriv</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;OpenSSHEOSPing&quot;.)</p> <dl> 
<dt><b>OpenSSHJunOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>junospass</b></dt> 
<dd>see above</dd> 
<dt><b>junosuser</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>psource</b></dt> 
<dd>see above</dd> 
<dt><b>source</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>junospass</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>junosuser</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>psource</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>source</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;OpenSSHJunOSPing&quot;.)</p> <dl> 
<dt><b>Qstat</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;Qstat&quot;.)</p> <dl> 
<dt><b>Radius</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>allowreject</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above</dd> 
<dt><b>nas_ip_address</b></dt> 
<dd>see above</dd> 
<dt><b>password</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>secret</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>username</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>allowreject</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>nas_ip_address</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>password</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>secret</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>username</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;Radius&quot;.)</p> <dl> 
<dt><b>RemoteFPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;RemoteFPing&quot;.)</p> <dl> 
<dt><b>SSH</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>keytype</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>keytype</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;SSH&quot;.)</p> <dl> 
<dt><b>SendEmail</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;SendEmail&quot;.)</p> <dl> 
<dt><b>SipSak</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>keep_second</b></dt> 
<dd>see above</dd> 
<dt><b>params</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>sipsak_timeout</b></dt> 
<dd>see above</dd> 
<dt><b>user</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>keep_second</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>params</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>sipsak_timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>user</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;SipSak&quot;.)</p> <dl> 
<dt><b>TCPPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;TCPPing&quot;.)</p> <dl> 
<dt><b>TacacsPlus</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>authtype</b></dt> 
<dd>see above</dd> 
<dt><b>mininterval</b></dt> 
<dd>see above</dd> 
<dt><b>password</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>port</b></dt> 
<dd>see above</dd> 
<dt><b>secret</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd> 
<dt><b>username</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>authtype</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>mininterval</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>password</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>port</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>secret</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>username</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;TacacsPlus&quot;.)</p> <dl> 
<dt><b>TelnetIOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>iospass</b></dt> 
<dd>see above</dd> 
<dt><b>iosuser</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>psource</b></dt> 
<dd>see above</dd> 
<dt><b>source</b></dt> 
<dd>see above</dd> 
<dt><b>vrf</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iospass</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>iosuser</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>psource</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>source</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>vrf</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;TelnetIOSPing&quot;.)</p> <dl> 
<dt><b>TelnetJunOSPing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>junospass</b></dt> 
<dd>see above</dd> 
<dt><b>junosuser</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>psource</b></dt> 
<dd>see above</dd> 
<dt><b>source</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>junospass</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>junosuser</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>psource</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>source</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;TelnetJunOSPing&quot;.)</p> <dl> 
<dt><b>TraceroutePing</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>desthost</b></dt> 
<dd>see above</dd> 
<dt><b>host</b></dt> 
<dd>see above</dd> 
<dt><b>maxttl</b></dt> 
<dd>see above</dd> 
<dt><b>minttl</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>wait</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>desthost</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>maxttl</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>minttl</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>wait</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;TraceroutePing&quot;.)</p> <dl> 
<dt><b>WebProxyFilter</b>: (See the separate module documentation for details about each variable.)</dt> 
<dd>The following new variables are valid:</dd>
</dl> <dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above</dd> 
<dt><b>deny_re</b></dt> 
<dd>see above</dd> 
<dt><b>more_hosts</b></dt> 
<dd>see above</dd> 
<dt><b>pings</b></dt> 
<dd>see above</dd> 
<dt><b>timeout</b></dt> 
<dd>see above</dd>
</dl> <p>Syntax changes for subsection <b>/[-_0-9a-zA-Z]+/</b></p>

<p>The following new variables are valid:</p><dl> 
<dt><b>/^influx_.+/</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>deny_re</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>more_hosts</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>pings</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>see above <p>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</p> </dd>
</dl>  <p>(End of dynamical grammar changes for variable &quot;probe&quot; example value &quot;WebProxyFilter&quot;.)</p> <p>(End of dynamical grammar changes for example values of variable &quot;probe&quot;.)</p> <h3>*** Alerts ***</h3>
<p>The Alert section lets you setup loss and RTT pattern detectors. After each round of polling, SmokePing will examine its data and determine which detectors match. Detectors are enabled per target and get inherited by the targets children.</p>
<p>Detectors are not just simple thresholds which go off at first sight of a problem. They are configurable to detect special loss or RTT patterns. They let you look at a number of past readings to make a more educated decision on what kind of alert should be sent, or if an alert should be sent at all.</p>
<p>The patterns are numbers prefixed with an operator indicating the type of comparison required for a match.</p>
<p>The following RTT pattern detects if a target's RTT goes from constantly below 10ms to constantly 100ms and more:</p>

<pre> old ------------------------------&gt; new
 &lt;10,&lt;10,&lt;10,&lt;10,&lt;10,&gt;10,&gt;100,&gt;100,&gt;100
</pre>
<p>Loss patterns work in a similar way, except that the loss is defined as the percentage the total number of received packets is of the total number of packets sent.</p>

<pre> old ------------------------------&gt; new
 ==0%,==0%,==0%,==0%,&gt;20%,&gt;20%,&gt;=20%
</pre>
<p>Apart from normal numbers, patterns can also contain the values <b>*</b> which is true for all values regardless of the operator. And <b>U</b> which is true for <b>unknown</b> data together with the <b>==</b> and <b>=!</b> operators.</p>
<p>Detectors normally act on state changes. This has the disadvantage, that they will fail to find conditions which were already present when launching smokeping. For this it is possible to write detectors that begin with the special value <b>==S</b> it is inserted whenever smokeping is started up.</p>
<p>You can write</p>

<pre> ==S,&gt;20%,&gt;20%
</pre>
<p>to detect lines that have been losing more than 20% of the packets for two periods after startup.</p>
<p>If you want to make sure a value within a certain range you can use two conditions in one element</p>

<pre> &gt;45%&lt;=55%
</pre>
<p>Sometimes it may be that conditions occur at irregular intervals. But still you only want to throw an alert if they occur several times within a certain time period. The operator <b>*X*</b> will ignore up to <i>X</i> values and still let the pattern match:</p>

<pre>  &gt;10%,*10*,&gt;10%
</pre>
<p>will fire if more than 10% of the packets have been lost at least twice over the last 10 samples.</p>
<p>A complete example</p>

<pre> *** Alerts ***
 to = admin@company.xy,peter@home.xy
 from = smokealert@company.xy
 +lossdetect
 type = loss
 # in percent
 pattern = ==0%,==0%,==0%,==0%,&gt;20%,&gt;20%,&gt;20%
 comment = suddenly there is packet loss
 +miniloss
 type = loss
 # in percent
 pattern = &gt;0%,*12*,&gt;0%,*12*,&gt;0%
 comment = detected loss 3 times over the last two hours
 +rttdetect
 type = rtt
 # in milliseconds
 pattern = &lt;10,&lt;10,&lt;10,&lt;10,&lt;10,&lt;100,&gt;100,&gt;100,&gt;100
 comment = routing messed up again ?
 +rttbadstart
 type = rtt
 # in milliseconds
 pattern = ==S,==U
 comment = offline at startup
</pre>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>to</b> <i>(mandatory setting)</i></dt> 
<dd>Either an email address to send alerts to, or the name of a program to execute when an alert matches. To call a program, the first character of the <b>to</b> value must be a pipe symbol &quot;|&quot;. The program will the be called whenever an alert matches, using the following 5 arguments (except if <b>edgetrigger</b> is 'yes'; see below): <b>name-of-alert</b>, <b>target</b>, <b>loss-pattern</b>, <b>rtt-pattern</b>, <b>hostname</b>. You can also provide a comma separated list of addresses and programs.</dd> 
<dt><b>from</b> <i>(mandatory setting)</i></dt> 
<dd>who should alerts appear to be coming from ?</dd> 
<dt><b>edgetrigger</b></dt> 
<dd>The alert notifications and/or the programs executed are normally triggered every time the alert matches. If this variable is set to 'yes', they will be triggered only when the alert's state is changed, ie. when it's raised and when it's cleared. Subsequent matches of the same alert will thus not trigger a notification. <p>When this variable is set to 'yes', a notification program (see the <b>to</b> variable documentation above) will get a sixth argument, <b>raise</b>, which has the value 1 if the alert was just raised and 0 if it was cleared.</p> <p>Default value: edgetrigger = no</p> </dd> 
<dt><b>mailtemplate</b></dt> 
<dd>When sending out mails for alerts, smokeping normally uses an internally generated message. With the mailtemplate you can specify a filename for a custom template. The file should contain a 'Subject: ...' line. The rest of the file should contain text. The all <b>&lt;##</b><i>keyword</i><b>##&gt;</b> type strings will get replaced in the template before it is sent out. the following keywords are supported:  <pre> &lt;##ALERT##&gt;    - target name
 &lt;##WHAT##&gt;     - status (is active, was raised, was cleared)
 &lt;##LINE##&gt;     - path in the config tree
 &lt;##URL##&gt;      - webpage for graph
 &lt;##STAMP##&gt;    - date and time 
 &lt;##PAT##&gt;      - pattern that matched the alert
 &lt;##LOSS##&gt;     - loss history
 &lt;##RTT##&gt;      - rtt history
 &lt;##COMMENT##&gt;  - comment
    </pre> </dd>
</dl>
<p>The following sections are valid on level 1:</p>
<dl> 
<dt><b>+/[^\s,]+/</b></dt> 
<dd>The following variables can be set in this section:</dd>
</dl> <dl> 
<dt><b>type</b> <i>(mandatory setting)</i></dt> 
<dd>Currently the pattern types <b>rtt</b> and <b>loss</b> and <b>matcher</b> are known. <p>Matchers are plugin modules that extend the alert conditions. Known matchers are Avgratio, CheckLatency, CheckLoss, ConsecutiveLoss, ExpLoss, Median, Medratio.</p> <p>See the documentation of the corresponding matcher module (eg. Smokeping::matchers::Avgratio) for instructions on configuring it.</p> </dd> 
<dt><b>pattern</b> <i>(mandatory setting)</i></dt> 
<dd>a comma separated list of comparison operators and numbers. rtt patterns are in milliseconds, loss patterns are in percents</dd> 
<dt><b>comment</b> <i>(mandatory setting)</i></dt> 
 
<dt><b>to</b></dt> 
<dd>Similar to the &quot;to&quot; parameter on the top-level except that it will only be used IN ADDITION to the value of the toplevel parameter. Same rules apply.</dd> 
<dt><b>edgetrigger</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here. <p>Default value: edgetrigger = no</p> </dd> 
<dt><b>mailtemplate</b></dt> 
<dd>This variable <i>inherits</i> its value from the parent section if nothing is specified here.</dd> 
<dt><b>priority</b></dt> 
<dd>if multiple alerts 'match' only the one with the highest priority (lowest number) will cause and alert to be sent. Alerts without priority will be sent in any case.</dd>
</dl>  <h3>*** Slaves ***</h3>
<p>Your smokeping can remote control other somkeping instances running in slave mode on different hosts. Use this section to tell your master smokeping about the slaves you are going to use.</p>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>secrets</b> <i>(mandatory setting)</i></dt> 
<dd>The slave secrets file contains one line per slave with the name of the slave followed by a colon and the secret:  <pre> slave1:secret1
 slave2:secret2
 ...
    </pre> <p>Note that these secrets combined with a man-in-the-middle attack effectively give shell access to the corresponding slaves (see smokeping_master_slave), so the file should be appropriately protected and the secrets should not be easily crackable.</p> </dd>
</dl>
<p>The following sections are valid on level 1:</p>
<dl> 
<dt><b>+/[-_0-9a-zA-Z.]+/</b></dt> 
<dd>Define some basic properties for the slave. <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>display_name</b> <i>(mandatory setting)</i></dt> 
<dd>Name of the Slave host.</dd> 
<dt><b>location</b></dt> 
<dd>Where is the slave located.</dd> 
<dt><b>color</b> <i>(mandatory setting)</i></dt> 
<dd>Color for the slave in graphs where input from multiple hosts is presented.</dd>
</dl> <p>The following sections are valid on level 2:</p>
<dl> 
<dt><b>++override</b></dt> 
<dd>If part of the configuration information must be overwritten to match the settings of the you can specify this in this section. A setting is overwritten by giving the full path of the configuration variable. If you have this configuration in the Probes section:  <pre> *** Probes ***
 +FPing
 binary = /usr/sepp/bin/fping
    </pre> <p>You can override it for a particular slave like this:</p>  <pre> ++override
 Probes.FPing.binary = /usr/bin/fping
    </pre> <p>The following variables can be set in this section:</p> </dd>
</dl> <dl> 
<dt><b>/\S+/</b></dt> 

</dl>   <h3>*** InfluxDB ***</h3>
<p>If you want to export data to an InfluxDB database, fill in this section.</p>
<p>The following variables can be set in this section:</p>
<dl> 
<dt><b>host</b> <i>(mandatory setting)</i></dt> 
<dd>The FQDN or IP address of your InfluxDB server. For example 'localhost', 'influx.example.org' or '127.0.0.1'</dd> 
<dt><b>port</b></dt> 
<dd>The port of your InfluxDB server. Default is 8086 <p>Default value: port = 8086</p> </dd> 
<dt><b>timeout</b></dt> 
<dd>Connection timeout to InfluxDB in seconds. Default is 15s. Too big of a timeout will cause polling errors when InfluxDB is down. <p>Default value: timeout = 15</p> </dd> 
<dt><b>database</b> <i>(mandatory setting)</i></dt> 
<dd>Database name (where to write the data) within InfluxDB. If it doesn't exist, it will be created when writing data.</dd> 
<dt><b>username</b></dt> 
<dd>Username for authentication to InfluxDB. If not supplied, no authentication is attempted.</dd> 
<dt><b>password</b></dt> 
<dd>Password for authentication to InfluxDB. If not supplied, no authentication is attempted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-smokeping/">smokeping</a></b>(1),<b><a href="/docs/linux/man/7-smokeping_master_slave/">smokeping_master_slave</a></b>(7),<b><a href="/docs/linux/man/1-smokeping_cgi/">smokeping_cgi</a></b>(1)</p>
<p>Matchers:</p>
<p><b><a href="/docs/linux/man/3-smokeping_matchers_avgratio/">Smokeping_matchers_Avgratio</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_matchers_checklatency/">Smokeping_matchers_CheckLatency</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_matchers_checkloss/">Smokeping_matchers_CheckLoss</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_matchers_exploss/">Smokeping_matchers_ExpLoss</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_matchers_median/">Smokeping_matchers_Median</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_matchers_medratio/">Smokeping_matchers_Medratio</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_matchers_base/">Smokeping_matchers_base</a></b>(3)</p>
<p>Probes:</p>
<p><b><a href="/docs/linux/man/3-smokeping_probes_ciscorttmondns/">Smokeping_probes_CiscoRTTMonDNS</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_ciscorttmonechoicmp/">Smokeping_probes_CiscoRTTMonEchoICMP</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_ciscorttmontcpconnect/">Smokeping_probes_CiscoRTTMonTcpConnect</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_curl/">Smokeping_probes_Curl</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_dns/">Smokeping_probes_DNS</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_dismanping/">Smokeping_probes_DismanPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echoping/">Smokeping_probes_EchoPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingchargen/">Smokeping_probes_EchoPingChargen</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingdns/">Smokeping_probes_EchoPingDNS</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingdiscard/">Smokeping_probes_EchoPingDiscard</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopinghttp/">Smokeping_probes_EchoPingHttp</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopinghttps/">Smokeping_probes_EchoPingHttps</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingicp/">Smokeping_probes_EchoPingIcp</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingldap/">Smokeping_probes_EchoPingLDAP</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingplugin/">Smokeping_probes_EchoPingPlugin</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingsmtp/">Smokeping_probes_EchoPingSmtp</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_echopingwhois/">Smokeping_probes_EchoPingWhois</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_fping/">Smokeping_probes_FPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_fping6/">Smokeping_probes_FPing6</a></b>(3), <b>Smokeping_probes_FPingContinuous</b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_ftptransfer/">Smokeping_probes_FTPtransfer</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_iosping/">Smokeping_probes_IOSPing</a></b>(3), <b>Smokeping_probes_IRTT</b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_ldap/">Smokeping_probes_LDAP</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_nfsping/">Smokeping_probes_NFSping</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_openssheosping/">Smokeping_probes_OpenSSHEOSPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_opensshjunosping/">Smokeping_probes_OpenSSHJunOSPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_qstat/">Smokeping_probes_Qstat</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_radius/">Smokeping_probes_Radius</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_remotefping/">Smokeping_probes_RemoteFPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_ssh/">Smokeping_probes_SSH</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_sendemail/">Smokeping_probes_SendEmail</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_sipsak/">Smokeping_probes_SipSak</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_tcpping/">Smokeping_probes_TCPPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_tacacsplus/">Smokeping_probes_TacacsPlus</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_telnetiosping/">Smokeping_probes_TelnetIOSPing</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_telnetjunosping/">Smokeping_probes_TelnetJunOSPing</a></b>(3), <b>Smokeping_probes_TraceroutePing</b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_webproxyfilter/">Smokeping_probes_WebProxyFilter</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_base/">Smokeping_probes_base</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_basefork/">Smokeping_probes_basefork</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_basevars/">Smokeping_probes_basevars</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_passwordchecker/">Smokeping_probes_passwordchecker</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_probes_skel/">Smokeping_probes_skel</a></b>(3)</p>
<p>Sorters:</p>
<p><b><a href="/docs/linux/man/3-smokeping_sorters_loss/">Smokeping_sorters_Loss</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_sorters_max/">Smokeping_sorters_Max</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_sorters_median/">Smokeping_sorters_Median</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_sorters_stddev/">Smokeping_sorters_StdDev</a></b>(3), <b><a href="/docs/linux/man/3-smokeping_sorters_base/">Smokeping_sorters_base</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2007 by Tobias Oetiker. All right reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
