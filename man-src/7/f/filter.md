---
title: "filter(7)"
name: "filter"
section: "7"
letter: "f"
url: "/docs/linux/man/7-filter/"
description: "filter – cups file conversion filter interface"
---

<p>filter – cups file conversion filter interface</p> <h2>SYNOPSIS</h2>
<p>filter job user title num-copies options [ filename ]</p><pre><code>#include &lt;cups/cups.h&gt;
ssize_t cupsBackChannelRead(char *buffer, size_t bytes,
                            double timeout);
cups_sc_status_t cupsSideChannelDoRequest(cups_sc_command_t command,
                                          char *data, int *datalen,
                                          double timeout);
#include &lt;cups/ppd.h&gt;
const char *cupsGetOption(const char *name, int num_options,
                 cups_option_t *options);
int cupsMarkOptions(ppd_file_t *ppd, int num_options,
                    cups_option_t *options);
int cupsParseOptions(const char *arg, int num_options,
                     cups_option_t **options);
ppd_choice_t *ppdFindMarkedChoice(ppd_file_t *ppd, const char *keyword);
void ppdMarkDefaults(ppd_file_t *ppd);
ppd_file_t *ppdOpenFile(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>The CUPS filter interface provides a standard method for adding support for new document types or printers to CUPS. Each filter is capable of converting from one or more input formats to another format that can either be printed directly or piped into another filter to get it to a printable format.</p>
<p>Filters <b>MUST</b> be capable of reading from a filename on the command-line or from the standard input, copying the standard input to a temporary file as required by the file format. All output <b>MUST</b> be sent to the standard output. Filters <b>MUST NOT</b> attempt to communicate directly with the printer, other processes, or other services.</p>
<p>The command name (<i>argv[0]</i>) is set to the name of the destination printer but is also available in the <b>PRINTER</b><i> environment variable.</i></p> <h2>OPTIONS</h2>
<p>Options are passed in <i>argv[5]</i> and are encoded from the corresponding IPP attributes used when the job was submitted. Use the <b>cupsParseOptions</b>() function to load the options into a <b>cups_option_t</b> array and the <b>cupsGetOption</b>() function to get the value of a specific attribute. Be careful to look for common aliases of IPP attributes such as &quot;landscape&quot; for the IPP &quot;orientation-requested&quot; attribute.</p>
<p>Options passed on the command-line typically do not include the default choices the printer's PPD file. Use the <b>ppdMarkDefaults</b>() and <b>cupsMarkOptions</b>() functions in the CUPS library to apply the options to the PPD defaults and map any IPP attributes to the corresponding PPD options. Use <b>ppdFindMarkedChoice</b>() to get the user-selected choice for a PPD option. For example, a filter might use the following code to determine the current value of the <b>Duplex</b> PPD option:</p>
<pre>    ppd_file_t *ppd = ppdOpenFile(getenv(&quot;PPD&quot;));
    cups_option_t *options = NULL;
    int num_options = cupsParseOptions(argv[5], 0, &amp;options);
    ppdMarkDefaults(ppd);
    cupsMarkOptions(ppd, num_options, options);
    ppd_choice_t *choice = ppdFindMarkedChoice(ppd, &quot;Duplex&quot;);</pre>
<p>Raster filters should use option choices set through the raster page header, as those reflect the options in effect for a given page. Options specified on the command-line determine the default values for the entire job, which can be overridden on a per-page basis.</p> <h2>LOG MESSAGES</h2>
<p>Messages sent to the standard error are generally stored in the printer's &quot;printer-state-message&quot; attribute and the current <b>ErrorLog</b> file. Each line begins with a standard prefix:</p>
<dl> 
<dt><b>ALERT: </b><i>message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute and adds the specified message to the current <b>ErrorLog</b> using the &quot;alert&quot; log level.</dd> 
<dt><b>ATTR: </b><i>attribute=value </i>[ <i>... attribute=value</i>]</dt> 
<dd>Sets the named job or printer attribute(s). The following job attributes can be set: &quot;job-media-progress&quot;. The following printer attributes can be set: &quot;auth-info-required&quot;, &quot;marker-colors&quot;, &quot;marker-high-levels&quot;, &quot;marker-levels&quot;, &quot;marker-low-levels&quot;, &quot;marker-message&quot;, &quot;marker-names&quot;, &quot;marker-types&quot;, &quot;printer-alert&quot;, and &quot;printer-alert-description&quot;.</dd> 
<dt><b>CRIT: </b><i>message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute and adds the specified message to the current <b>ErrorLog</b> using the &quot;critical&quot; log level.</dd> 
<dt><b>DEBUG: </b><i>message</i></dt> 
<dd>Adds the specified message to the current <b>ErrorLog</b> using the &quot;debug&quot; log level. <b>DEBUG</b> messages are never stored in the &quot;printer-state-message&quot; attribute.</dd> 
<dt><b>DEBUG2: </b><i>message</i></dt> 
<dd>Adds the specified message to the current <b>ErrorLog</b> using the &quot;debug2&quot; log level. <b>DEBUG2</b> messages are never stored in the &quot;printer-state-message&quot; attribute.</dd> 
<dt><b>EMERG: </b><i>message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute and adds the specified message to the current <b>ErrorLog</b> using the &quot;emergency&quot; log level.</dd> 
<dt><b>ERROR:</b><i> message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute and adds the specified message to the current <b>ErrorLog</b> using the &quot;error&quot; log level.</dd> 
<dt><b>INFO:</b><i> message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute. If the current <b>LogLevel</b> is set to &quot;debug2&quot;, also adds the specified message to the current <b>ErrorLog</b> using the &quot;info&quot; log level.</dd> 
<dt><b>NOTICE:</b><i> message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute and adds the specified message to the current <b>ErrorLog</b> using the &quot;notice&quot; log level.</dd> 
<dt><b>PAGE:</b><i> page-number #-copies</i></dt> 
 
<dt><b>PAGE:</b><i> total #-pages</i></dt> 
<dd>Adds an entry to the current <b>PageLog</b>. The first form adds <i>#-copies</i> to the &quot;job-media-sheets-completed&quot; attribute. The second form sets the &quot;job-media-sheets-completed&quot; attribute to <i>#-pages</i>.</dd> 
<dt><b>PPD:</b><i> Keyword=Value</i> [ <i>... KeywordN=Value</i> ]</dt> 
<dd>Sets the named keywords in the printer's PPD file. This is typically used to update default option keywords such as <b>DefaultPageSize</b> and the various installable options in the PPD file.</dd> 
<dt><b>STATE:</b><i> printer-state-reason </i>[ <i>... printer-state-reason</i> ]</dt> 
 
<dt><b>STATE: +</b><i> printer-state-reason </i>[ <i>... printer-state-reason</i> ]</dt> 
 
<dt><b>STATE: -</b><i> printer-state-reason </i>[ <i>... printer-state-reason</i> ]</dt> 
<dd>Sets, adds, or removes &quot;printer-state-reason&quot; keywords for the current queue. Typically this is used to indicate media, ink, and toner conditions on a printer.</dd> 
<dt><b>WARNING:</b><i> message</i></dt> 
<dd>Sets the &quot;printer-state-message&quot; attribute and adds the specified message to the current <b>ErrorLog</b> using the &quot;warning&quot; log level.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are defined by the CUPS server when executing the filter:</p>
<dl> 
<dt><b>CHARSET</b></dt> 
<dd>The default text character set, typically &quot;utf-8&quot;.</dd> 
<dt><b>CLASS</b></dt> 
<dd>When a job is submitted to a printer class, contains the name of the destination printer class. Otherwise this environment variable will not be set.</dd> 
<dt><b>CONTENT_TYPE</b></dt> 
<dd>The MIME media type associated with the submitted job file, for example &quot;application/postscript&quot;.</dd> 
<dt><b>CUPS_CACHEDIR</b></dt> 
<dd>The directory where semi-persistent cache files can be found and stored.</dd> 
<dt><b>CUPS_DATADIR</b></dt> 
<dd>The directory where data files can be found.</dd> 
<dt><b>CUPS_FILETYPE</b></dt> 
<dd>The type of file being printed: &quot;job-sheet&quot; for a banner page and &quot;document&quot; for a regular print file.</dd> 
<dt><b>CUPS_MAX_MESSAGE</b></dt> 
<dd>The maximum size of a message sent to <i>stderr</i>, including any leading prefix and the trailing newline.</dd> 
<dt><b>CUPS_SERVERROOT</b></dt> 
<dd>The root directory of the server.</dd> 
<dt><b>FINAL_CONTENT_TYPE</b></dt> 
<dd>The MIME media type associated with the output destined for the printer, for example &quot;application/vnd.cups-postscript&quot;.</dd> 
<dt><b>LANG</b></dt> 
<dd>The default language locale (typically C or en).</dd> 
<dt><b>PATH</b></dt> 
<dd>The standard execution path for external programs that may be run by the filter.</dd> 
<dt><b>PPD</b></dt> 
<dd>The full pathname of the PostScript Printer Description (PPD) file for this printer.</dd> 
<dt><b>PRINTER</b></dt> 
<dd>The name of the printer.</dd> 
<dt><b>RIP_CACHE</b></dt> 
<dd>The recommended amount of memory to use for Raster Image Processors (RIPs).</dd> 
<dt><b>SOFTWARE</b></dt> 
<dd>The name and version number of the server (typically CUPS/<i>major.minor</i>).</dd> 
<dt><b>TZ</b></dt> 
<dd>The timezone of the server.</dd> 
<dt><b>USER</b></dt> 
<dd>The user executing the filter, typically &quot;lp&quot; or &quot;root&quot;; consult the <i>cups-files.conf</i> file for the current setting.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>While the filter interface is compatible with System V interface scripts, CUPS does not support System V interface scripts.</p> <h2>NOTES</h2>
<p>CUPS printer drivers and backends are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p>
<p>CUPS filters are not meant to be run directly by the user. Aside from the legacy System V interface issues (<i>argv[0]</i> is the printer name), CUPS filters also expect specific environment variables and file descriptors, and typically run in a user session that (on macOS) has additional restrictions that affect how it runs. Unless you are a developer and know what you are doing, please do not run filters directly. Instead, use the <b><a href="/docs/linux/man/8-cupsfilter/">cupsfilter</a></b>(8) program to use the appropriate filters to do the conversions you need.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-backend/">backend</a></b>(7), <b><a href="/docs/linux/man/1-cups/">cups</a></b>(1), <b>cups-files.conf</b>(5), <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <b><a href="/docs/linux/man/8-cupsfilter/">cupsfilter</a></b>(8), <br/> CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
