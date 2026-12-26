---
title: "mariadb-report(1)"
name: "mariadb-report"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-report/"
description: "mysqlreport – Makes a friendly report of important MySQL status values"
---

<p>mysqlreport – Makes a friendly report of important MySQL status values</p> <h2>SYNTAX</h2>
<p>mysqlreport [<i>options</i>]</p> <h2>DESCRIPTION</h2>
<p>mysqlreport makes a friendly report of important MySQL status values. Actually, it makes a friendly report of nearly every status value from SHOW STATUS. Unlike SHOW STATUS which simply dumps over 100 values to screen in one long list, mysqlreport interprets and formats the values and presents the basic values and many more inferred values in a human-readable format. Numerous example reports are available at the mysqlreport web page at http://hackmysql.com/mysqlreport.</p>
<p>The benefit of mysqlreport is that it allows you to very quickly see a wide array of performance indicators for your MySQL server which would otherwise need to be calculated by hand from all the various SHOW STATUS values. For example, the Index Read Ratio is an important value but it's not present in SHOW STATUS; it's an inferred value (the ratio of Key_reads to Key_read_requests).</p>
<p>This documentation outlines all the command line options in mysqlreport, most of which control which reports are printed. This document does not address how to interpret these reports; that topic is covered in the document Guide To Understanding mysqlreport at http://hackmysql.com/mysqlreportguide.</p>
 <h2>OPTIONS</h2>
<p>Technically, command line options are in the form --option, but -option works too. All options can be abbreviated if the abbreviation is unique. For example, option --host can be abbreviated --ho but not --h because --h is ambiguous: it could mean --host or --help.</p>

<dl> 
<dt><b>--help</b></dt> 
<dd>Output help information and exit.  </dd> 
<dt><b>--user USER</b></dt> 
 
<dt><b>--password</b></dt> 
<dd>As of version 2.3 --password can take the password on the command line like &quot;--password FOO&quot;. Using --password alone without giving a password on the command line causes mysqlreport to prompt for a password.  </dd> 
<dt><b>--host ADDRESS</b></dt> 
 
<dt><b>--port PORT</b></dt> 
 
<dt><b>--socket SOCKET</b></dt> 
 
<dt><b>--no-mycnf</b></dt> 
<dd>--no-mycnf makes mysqlreport not read ~/.my.cnf which it does by default otherwise. --user and --password always override values from ~/.my.cnf.  </dd> 
<dt><b>--dtq</b></dt> 
<dd>Print Distribution of Total Queries (DTQ) report (under Total in Questions report). Queries (or Questions) can be divided into four main areas: DMS (see --dms below), Com_ (see --com below), COM_QUIT (see COM_QUIT and Questions at http://hackmysql.com/com_quit), and Unknown. --dtq lists the number of queries in each of these areas in descending order.  </dd> 
<dt><b>--dms</b></dt> 
<dd>Print Data Manipulation Statements (DMS) report (under DMS in Questions report). DMS are those from the MySQL manual section 13.2. Data Manipulation Statements. (Currently, mysqlreport considers only SELECT, INSERT, REPLACE, UPDATE, and DELETE.) Each DMS is listed in descending order by count.  </dd> 
<dt><b>--com N</b></dt> 
<dd>Print top N number of non-DMS Com_ status values in descending order (after DMS in Questions report). If N is not given, default is 3. Such non-DMS Com_ values include Com_change_db, Com_show_tables, Com_rollback, etc.  </dd> 
<dt><b>--sas</b></dt> 
<dd>Print report for Select_ and Sort_ status values (after Questions report). See MySQL Select and Sort Status Variables at http://hackmysql.com/selectandsort.  </dd> 
<dt><b>--tab</b></dt> 
<dd>Print Threads, Aborted, and Bytes status reports (after Created temp report). As of mysqlreport v2.3 the Threads report reports on all Threads_ status values.  </dd> 
<dt><b>--qcache</b></dt> 
<dd>Print Query Cache report.</dd> 
<dt><b>--all</b></dt> 
<dd>Equivalent to &quot;--dtq --dms --com 3 --sas --qcache&quot;. (Notice --tab is not invoked by --all.)  </dd> 
<dt><b>--infile FILE</b></dt> 
<dd>Instead of getting SHOW STATUS values from MySQL, read values from FILE. FILE is often a copy of the output of SHOW STATUS including formatting characters (|, +, -). mysqlreport expects FILE to have the format &quot; value number &quot; where value is only alpha and underscore characters (A-Z and _) and number is a positive integer. Anything before, between, or after value and number is ignored. mysqlreport also needs the following MySQL server variables: version, table_cache, max_connections, key_buffer_size, query_cache_size. These values can be specified in INFILE in the format &quot;name = value&quot; where name is one of the aforementioned server variables and value is a positive integer with or without a trailing M and possible periods (for version). For example, to specify an 18M key_buffer_size: key_buffer_size = 18M. Or, a 256 table_cache: table_cache = 256. The M implies Megabytes not million, so 18M means 18,874,368 not 18,000,000. If these server variables are not specified the following defaults are used (respectively) which may cause strange values to be reported: 0.0.0, 64, 100, 8M, 0.  </dd> 
<dt><b>--outfile FILE</b></dt> 
<dd>After printing the report to screen, print the report to FILE too. Internally, mysqlreport always writes the report to a temp file first: /tmp/mysqlreport.PID on *nix, c:sqlreport.PID on Windows (PID is the script's process ID). Then it prints the temp file to screen. Then if --outfile is specified, the temp file is copied to OUTFILE. After --email (below), the temp file is deleted.  </dd> 
<dt><b>--email ADDRESS</b></dt> 
<dd>After printing the report to screen, email the report to ADDRESS. This option requires sendmail in /usr/sbin/, therefore it does not work on Windows. /usr/sbin/sendmail can be a sym link to qmail, for example, or any MTA that emulates sendmail's -t command line option and operation. The FROM: field is &quot;mysqlreport&quot;, SUBJECT: is &quot;MySQL status report&quot;.  </dd> 
<dt><b>--flush-status</b></dt> 
<dd>Execute a &quot;FLUSH STATUS;&quot; after generating the reports. If you do not have permissions in MySQL to do this an error from DBD::MariaDB::st will be printed after the reports.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel Nichter</p>
<p>If mysqlreport breaks, send me a message from http://hackmysql.com/feedback with the error.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mytop/">mytop</a>(1)</p>
<p>The comprehensive Guide To Understanding mysqlreport at http://hackmysql.com/mysqlreportguide.</p>
