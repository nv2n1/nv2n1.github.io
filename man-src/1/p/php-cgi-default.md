---
title: "php-cgi.default(1)"
name: "php-cgi-default"
section: "1"
letter: "p"
url: "/docs/linux/man/1-php-cgi-default/"
description: "php – PHP Command Line Interface 'CLI'"
---

<p>php – PHP Command Line Interface 'CLI'</p>
<p>php-cgi - PHP Common Gateway Interface 'CGI' command</p> <h2>SYNOPSIS</h2>
<p>php [options] [ -f ] file [[--] args...]</p><p>php [options] -r code [[--] args...]</p><p>php [options] [-B begin_code] -R code [-E end_code] [[--] args...]</p><p>php [options] [-B begin_code] -F file [-E end_code] [[--] args...]</p><p>php [options] -- [ args...]</p><p>php [options] -a</p><p>php [options] -S addr:port [-t docroot]</p><h2>DESCRIPTION</h2>
<p><b>PHP</b> is a widely-used general-purpose scripting language that is especially suited for Web development and can be embedded into HTML. This is the command line interface that enables you to do the following:</p>
<p>You can parse and execute files by using parameter -f followed by the name of the <i>file</i> to be executed.</p>
<p>Using parameter -r you can directly execute PHP <i>code</i> simply as you would do inside a <b>.php</b> file when using the <b>eval()</b> function.</p>
<p>It is also possible to process the standard input line by line using either the parameter -R or -F. In this mode each separate input line causes the <i>code</i> specified by -R or the <i>file</i> specified by -F to be executed. You can access the input line by <b>$argn</b>. While processing the input lines <b>$argi</b> contains the number of the actual line being processed. Further more the parameters -B and -E can be used to execute <i>code</i> (see -r) before and after all input lines have been processed respectively. Notice that the input is read from <b>STDIN</b> and therefore reading from <b>STDIN</b> explicitly changes the next input line or skips input lines.</p>
<p>PHP also contains an built-in web server for application development purpose. By using the -S option where <b>addr:port</b> point to a local address and port PHP will listen to HTTP requests on that address and port and serve files from the current working directory or the <b>docroot</b> passed by the -t option.</p>
<p>If a PHP file is provided to the command line when the built-in web server is used, it will be used as the router script. This script will be started at each HTTP request. The script output is returned to the browser, unless the router script returns the <b>false</b> value. If so, the built-in server falls back to the default behaviour, returning the requested resource as-is by looking up the files relative to the document root specified by the -t option, if provided.</p>
<p>If none of -r -f -B -R -F -E or -S is present but a single parameter is given then this parameter is taken as the filename to parse and execute (same as with -f). If no parameter is present then the standard input is read and executed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--interactive</b></dt> 
 
<dt><b>-a</b></dt> 
<dd>Run PHP interactively. This lets you enter snippets of PHP code that directly get executed. When readline support is enabled you can edit the lines and also have history support.</dd> 
<dt><b>--bindpath <i>address:port</i>|<i>port</i></b></dt> 
 
<dt><b>-b <i>address:port</i>|<i>port</i></b></dt> 
<dd>Bind Path for external FASTCGI Server mode (CGI only).</dd> 
<dt><b>--no-chdir</b></dt> 
 
<dt><b>-C</b></dt> 
<dd>Do not chdir to the script's directory (CGI only).</dd> 
<dt><b>--no-header</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Quiet-mode. Suppress HTTP header output (CGI only).</dd> 
<dt><b>--timing <i>count</i></b></dt> 
 
<dt><b>-T <i>count</i></b></dt> 
<dd>Measure execution time of script repeated count times (CGI only).</dd> 
<dt><b>--php-ini <i>path</i>|<i>file</i></b></dt> 
 
<dt><b>-c <i>path</i>|<i>file</i></b></dt> 
<dd>Look for <b>php.ini</b> file in the directory <i>path</i> or use the specified <i>file</i></dd> 
<dt><b>--no-php-ini</b></dt> 
 
<dt><b>-n</b></dt> 
<dd>No <b>php.ini</b> file will be used</dd> 
<dt><b>--define <i>foo</i>[=<i>bar</i>]</b></dt> 
 
<dt><b>-d <i>foo</i>[=<i>bar</i>]</b></dt> 
<dd>Define INI entry <i>foo</i> with value <i>bar</i></dd> 
<dt><b>-e</b></dt> 
<dd>Generate extended information for debugger/profiler</dd> 
<dt><b>--file <i>file</i></b></dt> 
 
<dt><b>-f <i>file</i></b></dt> 
<dd>Parse and execute <i>file</i></dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
<dd>This help</dd> 
<dt><b>--hide-args</b></dt> 
 
<dt><b>-H</b></dt> 
<dd>Hide script name (<i>file</i>) and parameters (<i>args...</i>) from external tools. For example you may want to use this when a php script is started as a daemon and the command line contains sensitive data such as passwords.</dd> 
<dt><b>--info</b></dt> 
 
<dt><b>-i</b></dt> 
<dd>PHP information and configuration</dd> 
<dt><b>--syntax-check</b></dt> 
 
<dt><b>-l</b></dt> 
<dd>Syntax check only (lint)</dd> 
<dt><b>--modules</b></dt> 
 
<dt><b>-m</b></dt> 
<dd>Show compiled in modules</dd> 
<dt><b>--run <i>code</i></b></dt> 
 
<dt><b>-r <i>code</i></b></dt> 
<dd>Run PHP <i>code</i> without using script tags <b>'&lt;?..?&gt;'</b></dd> 
<dt><b>--process-begin <i>code</i></b></dt> 
 
<dt><b>-B <i>begin_code</i></b></dt> 
<dd>Run PHP <i>begin_code</i> before processing input lines</dd> 
<dt><b>--process-code <i>code</i></b></dt> 
 
<dt><b>-R <i>code</i></b></dt> 
<dd>Run PHP <i>code</i> for every input line</dd> 
<dt><b>--process-file <i>file</i></b></dt> 
 
<dt><b>-F <i>file</i></b></dt> 
<dd>Parse and execute <i>file</i> for every input line</dd> 
<dt><b>--process-end <i>code</i></b></dt> 
 
<dt><b>-E <i>end_code</i></b></dt> 
<dd>Run PHP <i>end_code</i> after processing all input lines</dd> 
<dt><b>--syntax-highlight</b></dt> 
 
<dt><b>-s</b></dt> 
<dd>Output HTML syntax highlighted source</dd> 
<dt><b>--server <i>addr:port</i></b></dt> 
 
<dt><b>-S <i>addr:port</i></b></dt> 
<dd>Start built-in web server on the given local address and port</dd> 
<dt><b>--docroot <i>docroot</i></b></dt> 
 
<dt><b>-t <i>docroot</i></b></dt> 
<dd>Specify the document root to be used by the built-in web server</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Version number</dd> 
<dt><b>--strip</b></dt> 
 
<dt><b>-w</b></dt> 
<dd>Output source with stripped comments and whitespace <i>file</i></dd> 
<dt><i>args...</i></dt> 
<dd>Arguments passed to script. Use <b>'--'</b> <i>args</i> when first argument starts with <b>'-'</b> or script is read from stdin</dd> 
<dt><b>--rfunction</b></dt> 
<dd><i>name</i></dd> 
<dt><b>--rf</b></dt> 
<dd><i>name</i> Shows information about function <b>name</b></dd> 
<dt><b>--rclass</b></dt> 
<dd><i>name</i></dd> 
<dt><b>--rc</b></dt> 
<dd><i>name</i> Shows information about class <b>name</b></dd> 
<dt><b>--rextension</b></dt> 
<dd><i>name</i></dd> 
<dt><b>--re</b></dt> 
<dd><i>name</i> Shows information about extension <b>name</b></dd> 
<dt><b>--rzendextension</b></dt> 
<dd><i>name</i></dd> 
<dt><b>--rz</b></dt> 
<dd><i>name</i> Shows information about Zend extension <b>name</b></dd> 
<dt><b>--rextinfo</b></dt> 
<dd><i>name</i></dd> 
<dt><b>--ri</b></dt> 
<dd><i>name</i> Shows configuration for extension <b>name</b></dd> 
<dt><b>--ini</b></dt> 
<dd>Show configuration file names</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/php/@PHP_MAJOR_VERSION@.@PHP_MINOR_VERSION@/cli/php.ini</b></dt> 
<dd>The configuration file for the CLI version of PHP.</dd> 
<dt>+.B /etc/php/@PHP_MAJOR_VERSION@.@PHP_MINOR_VERSION@/cgi/php.ini</dt> 
<dd>+The configuration file for the CGI version of PHP. +.TP +.B /etc/php/@PHP_MAJOR_VERSION@.@PHP_MINOR_VERSION@/apache2/php.ini +The configuration file for the version of PHP that apache2 uses.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><i>php -r 'echo &quot;Hello World\n&quot;;'</i></dt> 
<dd>This command simply writes the text &quot;Hello World&quot; to standard out.</dd> 
<dt><i>php -r 'print_r(gd_info());'</i></dt> 
<dd>This shows the configuration of your gd extension. You can use this to easily check which image formats you can use. If you have any dynamic modules you may want to use the same ini file that php uses when executed from your webserver. There are more extensions which have such a function. For dba use:</dd>
</dl>
<p><i>php -r 'print_r(dba_handlers(1));'</i></p>
<dl> 
<dt><i>php -R 'echo strip_tags($argn).&quot;\n&quot;;'</i></dt> 
<dd>This PHP command strips off the HTML tags line by line and outputs the result. To see how it works you can first look at the following PHP command ´<i>php -d html_errors=1 -i</i>´ which uses PHP to output HTML formatted configuration information. If you then combine those two ´<i>php ...|php ...</i>´ you'll see what happens.</dd> 
<dt><i>php -E 'echo &quot;Lines: $argi\n&quot;;'</i></dt> 
<dd>Using this PHP command you can count the lines being input.</dd> 
<dt><i>php -R '@$l+=count(file($argn));' -E 'echo &quot;Lines:$l\n&quot;;'</i></dt> 
<dd>In this example PHP expects each input line being a file. It counts all lines of the files specified by each input line and shows the summarized result. You may combine this with tools like find and change the php scriptlet.</dd> 
<dt><i>php -R 'echo &quot;$argn\n&quot;; fgets(STDIN);'</i></dt> 
<dd>Since you have access to STDIN from within -B -R -F and -E you can skip certain input lines with your code. But note that in such cases $argi only counts the lines being processed by php itself. Having read this you will guess what the above program does: skipping every second input line.</dd>
</dl> <h2>TIPS</h2>
<p>You can use a shebang line to automatically invoke php from scripts. Only the CLI version of PHP will ignore such a first line as shown below:</p>

<p>#!/bin/php</p><p>&lt;?php</p>
<p> <br/> // your script</p>
<p>?&gt;</p> <h2>SEE ALSO</h2>
<p>For a more or less complete description of PHP look here:</p>
<p><b>https://www.php.net/manual/</b></p> <h2>BUGS</h2>
<p>You can view the list of known bugs or report any new bug you found at:</p>
<p><b>https://github.com/php/php-src/issues</b></p> <h2>AUTHORS</h2>
<p>The PHP Group: Thies C. Arntzen, Stig Bakken, Andi Gutmans, Rasmus Lerdorf, Sam Ruby, Sascha Schumann, Zeev Suraski, Jim Winstead, Andrei Zmievski.</p>
<p>Additional work for the CLI sapi was done by Edin Kadribasic, Marcus Boerger and Johannes Schlueter.</p>
<p>A List of active developers can be found here:</p>
<p><b>https://www.php.net/credits.php</b></p>
<p>And last but not least PHP was developed with the help of a huge amount of contributors all around the world.</p> <h2>VERSION INFORMATION</h2>
<p>This manpage describes <b>php</b>, version 8.5.9.</p> <h2>COPYRIGHT</h2>
<p>Copyright © The PHP Group</p>
<p>This source file is subject to version 3.01 of the PHP license, that is bundled with this package in the file LICENSE, and is available through the world-wide-web at the following url:</p>
<p><b>https://www.php.net/license/3_01.txt</b></p>
<p>If you did not receive a copy of the PHP license and are unable to obtain it through the world-wide-web, please send a note to <b>license@php.net</b> so we can mail you a copy immediately.</p>
