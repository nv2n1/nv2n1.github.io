---
title: "matrix.conf(5)"
name: "matrix-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-matrix-conf/"
description: "matrix.conf – matrix.pl configuration file"
---

<p>matrix.conf – matrix.pl configuration file</p> <h2>DESCRIPTION</h2>
<p><b>matrix.conf</b> is the setup configuration file for matrix.pl if you want to add an html frontend to <b>dbeacon</b>'s dumped xml file. Configuration variable are perl variables, used to dynamically modify the behavior of matrix.pl</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>$dumpfile</b> = <i>string</i>;</dt> 
<dd>Required variable. The path to dbeacon's xml dump file.</dd> 
<dt><b>$historydir</b> = <i>string</i>;</dt> 
<dd>This is where the history round robin database (rrd) will be stored. Be sure to have enough place to store it (about 30Mb per tuple (source/destination)).</dd> 
<dt><b>$verbose</b> = <i>integer</i>;</dt> 
<dd>Set it to 1 if you want a verbose output of the xml file parsing.</dd> 
<dt><b>$title</b> = <i>string</i>;</dt> 
<dd>The title of the generated html page. It can be anything as long as it respect the html syntax.</dd> 
<dt><b>$page_title</b> = <i>string</i>;</dt> 
<dd>The page title of the generated html page, that is the title which appears in the titlebar of your browser.</dd> 
<dt><b>$default_hideinfo</b> = <i>integer</i>;</dt> 
<dd>Whether you want or not to display the IPv4/IPv6 source info on the web page by default.</dd> 
<dt><b>$default_what</b> = <i>string</i>;</dt> 
<dd>The default matrix view on the html page, different view are 'asmorssm',</dd> 
<dt><b>$history_enabled</b> = <i>integer</i>;</dt> 
<dd>Whether you want or not to enable rrd history logging. This option requires the RRDs perl module (lib-perl-rrds) in Debian.</dd> 
<dt><b>$css_file</b> = <i>string</i>;</dt> 
<dd>Specify a CSS file to be used instead of the embedded default.</dd> 
<dt><b>$dump_update_delay</b> = <i>integer</i>;</dt> 
<dd>The delay between each dbeacon xml dump. This is used to detect out of date data.</dd> 
<dt><b>$flag_url_format</b> = <i>string</i>;</dt> 
<dd>A format that specifies the base URL to be used for displaying flags.</dd> 
<dt><b>$default_ssm_group</b> = <i>string</i>;</dt> 
<dd>The default SSM joining channel used by dbeacon.</dd> 
<dt><b>$debug</b> = <i>integer</i>;</dt> 
<dd>Used for debugging.</dd> 
<dt><b>$matrix_link_title</b> = <i>integer</i>;</dt> 
<dd>Displays a tooltip for each matrix cell that shows the current row/column crossing. This option is only available when $history_enabled is 1.</dd> 
<dt><b>$default_full_matrix </b> = <i>integer</i>;</dt> 
<dd>Whether you want to have a condensed or a full view of the matrix by default.</dd> 
<dt><b>$faq_page</b> = <i>string</i>;</dt> 
<dd>The base URL for the Frequently Asked Questions page.</dd>
</dl> <h2>BUGS</h2>
<p>Should be reported to the core developer Hugo Santos &lt;hugo@fivebits.net&gt;.</p> <h2>HISTORY</h2>
<p><b>matrix.conf</b> is the configuration file from matrix.pl and is a joint work of Hugo Santos, Sebastien Chaumontet and Mickael Hoerdt. It has been done in the early days of the m6bone, when nobody knew if the SPTs or RPTs were being used between hosts and also to evaluate the performance and deployment of SSM.</p>
