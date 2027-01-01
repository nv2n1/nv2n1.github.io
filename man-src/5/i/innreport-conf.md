---
title: "innreport.conf(5)"
name: "innreport-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-innreport-conf/"
description: "innreport.conf – Configuration file for innreport"
---

<p>innreport.conf – Configuration file for innreport</p> <h2>DESCRIPTION</h2>
<p>The file <i>pathetc</i>/innreport.conf permits configuring the behaviour of <b>innreport</b>. It consists of a series of lines; blank lines and what follows a number sign (&quot;#&quot;) in a line are ignored. The structure of this file is:</p>

<pre>    section default {
        libpath             &quot;/path/to/libraries&quot;;
        logpath             &quot;/path/to/logs&quot;;
        module              &quot;innreport_inn&quot;;
        display_conf_file   &quot;innreport-display.conf&quot;;
        unwanted_log        &quot;unwanted.log&quot;;
        text                true;
        html                true;  # Enable HTML reports.
        # Other options to set.
    };
</pre>
<p>Only this <i>default</i> section needs being configured. It begins with &quot;section default {&quot; and ends with &quot;};&quot;. Each line in the section consists of an option name followed with one or more spaces or tabulations, its value and a semi-colon &quot;;&quot;.</p>
<p>The <i>display_conf_file</i> option defines the name of the display configuration file to use. This file, located in <i>libpath</i>, has the same syntax as <i>innreport.conf</i>. If you want to use a custom display configuration, just rename the default <i>innreport-display.conf</i> file to another name, and set it in <i>display_conf_file</i> (otherwise, <i>innreport-display.conf</i> will be overwritten each time you update INN).</p>
<p>Sections defined in the display configuration file are used to parameterize the display, how and what to report, but should not normally be changed (unless you precisely know what you are doing). These sections are written in a domain-specific language not intended to be modified (you may break the reports, especially if changing <i>data</i>, <i>double</i>, <i>format</i>, <i>primary</i>, <i>sort</i>, <i>total</i> or <i>value</i> parameters). The easiest parameters to change, if needed, would be:</p>
<ul> <li><i>title</i> (the titles of sections in <b>innreport</b>),</li> <li><i>name</i> (the names of the columns),</li> <li><i>color</i> (the color of curves in the graphs),</li> <li><i>numbering</i> (a boolean value to configure whether each row of HTML reports is prefixed with a rank number),</li> <li><i>text</i>, <i>html</i>, and <i>skip</i> (boolean values to configure whether a given section should be present in respectively text, HTML or both reports),</li> <li><i>top</i> (the maximum number of values to display); you can specify different values for text and HTML reports with <i>top_text</i> and <i>top_html</i>.</li>
</ul> <h2>OPTIONS</h2>
<p>The following options can be set in the <i>default</i> section of the general configuration file <i>innreport.conf</i>:</p>
<dl> 
<dt><i>archive</i></dt> 
<dd>Sets whether HTML pages and graphs should be archived if HTML reports are enabled. When this option is set to &quot;true&quot;, which is the default, a date will be added in the file name of each report and each graph. Otherwise, only the latest HTML report is kept. <p>Use of the <b>-</b>[<b>no</b>]<b>archive</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>casesensitive</i></dt> 
<dd>When this option is set to &quot;true&quot;, which is the default, case sensitive searches are done in news log files for predetermined patterns. <p>Use of the <b>-</b>[<b>no</b>]<b>casesensitive</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>cycle</i></dt> 
<dd>Sets how many report files should be kept if HTML reports are enabled and archived. The default is &quot;0&quot;, meaning all archives are kept. The value &quot;none&quot; also means &quot;0&quot;. <p>Use of the <b>-cycle</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>display_conf_file</i></dt> 
<dd>Defines the display configuration file to use, located in the directory set with the <i>libpath</i> option. The default is &quot;innreport-display.conf&quot;.</dd> 
<dt><i>encoding</i></dt> 
<dd>Specifies the character set to use in XML and Content-Type declarations of HTML reports. The default is &quot;ISO-8859-1&quot;.</dd> 
<dt><i>footer</i></dt> 
<dd>Specifies a text to append to the end of the latest &quot;&lt;div&gt;&quot; tag of each HTML report, where the version of <b>innreport</b> is displayed. This option is unset by default.</dd> 
<dt><i>graph</i></dt> 
<dd>If the Perl graphic library <i>GD.pm</i> is installed and HTML reports are enabled, graphs are also generated in PNG if supported by &quot;GD&quot;, which is the case in modern versions (GIF will otherwise be generated). This option is set to &quot;true&quot; by default, meaning to enable graph generation. <p>Use of the <b>-</b>[<b>no</b>]<b>graph</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>graph_bg</i></dt> 
<dd>Specifies the background colour of graphs in HTML reports as an HTML hexadecimal colour value. The default is &quot;#FFFFFF&quot; (white).</dd> 
<dt><i>graph_fg</i></dt> 
<dd>Specifies the foreground colour of graphs in HTML reports as an HTML hexadecimal colour value. The default is &quot;#000000&quot; (black).</dd> 
<dt><i>graph_width</i></dt> 
<dd>Sets the width in pixels of graphs in HTML reports. The default is &quot;550&quot;.</dd> 
<dt><i>html</i></dt> 
<dd>This is a mandatory option with no default value. It serves two purposes: generating HTML reports besides the plain text report printed to standard output, and configuring in the sections other than <i>default</i> (in the display configuration file) whether a section of the report should be present in the HTML output. <p>If set to &quot;true&quot;, and the <b>-nohtml</b> flag not given when calling <b>innreport</b>, HTML reports will be generated. These reports will not contain sections individually having <i>html</i> set to &quot;false&quot; in the display configuration file (by default, everything is present in the HTML reports). Otherwise, if the <b>-nohtml</b> flag is given, no HTML reports will be generated.</p> <p>If set to &quot;false&quot;, and the <b>-html</b> flag not given when calling <b>innreport</b>, no HTML reports will be generated. Otherwise, if the <b>-html</b> flag is given, HTML reports will be generated but only the sections individually having <i>html</i> set to &quot;true&quot; in the display configuration file will be present in the reports.</p> </dd> 
<dt><i>html_body</i></dt> 
<dd>Specifies additional elements to append to the &quot;&lt;body&gt;&quot; tag of HTML reports. This option is unset by default. <p>Note that using this option leads to invalid XHTML. You should provide a custom CSS file with the <i>html_css_url</i> option instead.</p> </dd> 
<dt><i>html_css_url</i></dt> 
<dd>Specifies the name of a CSS file to use to apply a custom style to HTML reports. The file is located in the directory set with the <i>html_dir</i> option. It may also be a URL, in which case the file may be in another location. <p>If unset, which is the default, <b>innreport</b> creates a default <i>innreport.css</i> custom style sheet in <i>html_dir</i> and uses it for HTML reports.</p> <p>In case you wish to supply your own style, take a look at what is defined in the default CSS and the HTML reports, and adapt it for your needs. Across several <b>innreport</b> releases that may change classes, make sure to keep old class definitions for backward compatibility with previously generated HTML reports still referring to that custom file.</p> </dd> 
<dt><i>html_dir</i></dt> 
<dd>Sets the directory for web pages if HTML reports are enabled. The default is the value of <i>pathhttp</i> as set in <i>inn.conf</i>. <p>Use of the <b>-dir</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>html_file_extension</i></dt> 
<dd>Defines the file extension of generated HTML reports, if enabled. A dot (&quot;.&quot;) should begin the extension. The default is &quot;.html&quot;. <p>You may want to use &quot;.xhtml&quot; instead to let the web server serve correct MIME type, as <b>innreport</b> generates XHTML 1.1 pages.</p> </dd> 
<dt><i>html_footer_file</i></dt> 
<dd>Specifies the name of a file in <i>html_dir</i> whose contents will be appended just before the &quot;&lt;/body&gt;&quot; tag of each HTML report. This option is unset by default.</dd> 
<dt><i>html_header_file</i></dt> 
<dd>Specifies the name of a file in <i>html_dir</i> whose contents will be appended just after the &quot;&lt;body&gt;&quot; tag of each HTML report. This option is unset by default.</dd> 
<dt><i>html-unknown</i></dt> 
<dd>Whether to report unknown entries from news log files in HTML reports, when set to &quot;true&quot;. This option takes by default the same value as the one for text plain reports (as set with the <i>unknown</i> option). <p>Use of the <b>-</b>[<b>no</b>]<b>html-unknown</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>html_xsl_url</i></dt> 
<dd>Specifies the name of an XSL file to use to apply styling operations to HTML reports. The file is located in the directory set with the <i>html_dir</i> option. It may also be a URL, in which case the file may be in another location. <p>This option is unset by default. When set, a corresponding XML style sheet declaration is added to HTML reports. It may be useful for XHTML compliance with older browsers (see &lt;https://www.w3.org/MarkUp/2004/xhtml-faq#ie&gt;).</p> <p>More generally, if you are interested in XSL transformation, you may want to have a look at <i>innreport-filter.xslt</i> provided in the <i>contrib</i> directory.</p> </dd> 
<dt><i>img_dir</i></dt> 
<dd>Sets the web path for pictures in HTML pages if HTML reports are enabled, and graphs are wanted. The path is relative to the directory set with the <i>html_dir</i> option. The default is &quot;pics&quot;. <p>Use of the <b>-webpath</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>index</i></dt> 
<dd>Sets the name of the index web page if HTML reports are enabled. The default is &quot;index.html&quot;. <p>You may want to use &quot;index.xhtml&quot; instead to let the web server serve correct MIME type, as <b>innreport</b> generates XHTML 1.1 pages.</p> <p>Use of the <b>-index</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>libpath</i></dt> 
<dd>Defines the directory in which the Perl module set with the <i>module</i> option is located. This option is mandatory, and usually set to the same value as <i>pathlib</i> in <i>inn.conf</i>.</dd> 
<dt><i>logpath</i></dt> 
<dd>Defines the directory in which the log file for newsgroups not locally carried by the news server, as set with the <i>unwanted_log</i> option, is located. This option is mandatory, and usually set to the same value as <i>pathlog</i> in <i>inn.conf</i>.</dd> 
<dt><i>max_unknown</i></dt> 
<dd>How many unrecognized entries from news log files to report, when the <i>unknown</i> or <i>html-unknown</i> options are set. The default is &quot;50&quot;. Using &quot;-1&quot; means there is no limit. <p>Use of the <b>-maxunrec</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>module</i></dt> 
<dd>Defines the Perl module used by <b>innreport</b> to parse and summarize log files. This option is mandatory, and usually set to &quot;innreport_inn&quot;. This value should not normally be changed unless you know exactly what you are doing. The Perl module that will be loaded is <i>module.pm</i> located in the directory set with the <i>libpath</i> option.</dd> 
<dt><i>separator</i></dt> 
<dd>Sets the separator between hours, minutes and seconds in file names if HTML reports are enabled and archived. The default is &quot;.&quot; as &quot;:&quot; may not be properly read by all web browsers. Be careful <i>not</i> to use &quot;/&quot; as a separator, and to use only a valid file name character. <p>Use of the <b>-separator</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>text</i></dt> 
<dd>This is a mandatory option with no default value. <p>If set to &quot;true&quot;, <b>innreport</b> will print its text report to standard output. This report will not contain sections individually having <i>text</i> set to &quot;false&quot; in the display configuration file (by default, everything is present in the text report).</p> <p>If set to &quot;false&quot;, <b>innreport</b> will only print to standard output the sections individually having <i>text</i> set to &quot;true&quot; in the display configuration file (by default, the text report will be empty).</p> </dd> 
<dt><i>title</i></dt> 
<dd>Specifies the text to use as first words of text and HTML reports as well as in the title of HTML reports. By default, &quot;Daily Usenet report&quot; is used.</dd> 
<dt><i>transparent</i></dt> 
<dd>If set to &quot;true&quot;, the background of generated graphs in HTML reports will be transparent. The default is &quot;false&quot;.</dd> 
<dt><i>unknown</i></dt> 
<dd>Whether to report unknown entries from news log files in plain text reports, when set to &quot;true&quot;. This option is enabled by default. <p>Use of the <b>-</b>[<b>no</b>]<b>unknown</b> flag with <a href="/docs/linux/man/8-innreport/">innreport</a>(8) takes precedence over the configuration file.</p> </dd> 
<dt><i>unwanted_log</i></dt> 
<dd>Defines the name of the file used by <b>innreport</b> to maintain a count of the number of articles that were rejected because they were posted to newsgroups that do not exist in the <i>active</i> file of the news server. This file is updated by <b>innreport</b> while processing the <i>news.notice</i> log file and it is maintained in reverse numeric order (the most popular rejected group first). <p>This option is mandatory, and usually set to &quot;unwanted.log&quot;. This value should not normally be changed unless you know exactly what you are doing. The file is located in the directory set with the <i>logpath</i> option.</p> <p>Note that <i>logtrash</i> has to be set to true in <i>inn.conf</i> for this file to be generated.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Written by Julien Elie for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-innreport/">innreport</a>(8).</p>
