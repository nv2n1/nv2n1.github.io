---
title: "App::Yath::Options::Logging(3)"
name: "app-yath-options-logging"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-logging/"
description: "App::Yath::Options::Logging – Logging options for yath"
---

<p>App::Yath::Options::Logging – Logging options for yath</p> <h2>DESCRIPTION</h2>
<p>This is where the command line options for logging are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
<p><i>Logging Options</i></p>
<dl> 
<dt>--bzip2</dt> 
 
<dt>--bz2</dt> 
 
<dt>--bzip2_log</dt> 
 
<dt>-B</dt> 
 
<dt>--no-bzip2</dt> 
<dd>Use bzip2 compression when writing the log. This option implies -L. The .bz2 prefix is added to log file name for you</dd> 
<dt>--gzip</dt> 
 
<dt>--gz</dt> 
 
<dt>--gzip_log</dt> 
 
<dt>-G</dt> 
 
<dt>--no-gzip</dt> 
<dd>Use gzip compression when writing the log. This option implies -L. The .gz prefix is added to log file name for you</dd> 
<dt>--log</dt> 
 
<dt>-L</dt> 
 
<dt>--no-log</dt> 
<dd>Turn on logging</dd> 
<dt>--log-dir ARG</dt> 
 
<dt>--log-dir=ARG</dt> 
 
<dt>--no-log-dir</dt> 
<dd>Specify a log directory. Will fall back to the system temp dir.</dd> 
<dt>--log-file ARG</dt> 
 
<dt>--log-file=ARG</dt> 
 
<dt>-F ARG</dt> 
 
<dt>-F=ARG</dt> 
 
<dt>--no-log-file</dt> 
<dd>Specify the name of the log file. This option implies -L.</dd> 
<dt>--log-file-format ARG</dt> 
 
<dt>--log-file-format=ARG</dt> 
 
<dt>--lff ARG</dt> 
 
<dt>--lff=ARG</dt> 
 
<dt>--no-log-file-format</dt> 
<dd>Specify the format for automatically-generated log files. Overridden by --log-file, if given. This option implies -L (Default: \$YATH_LOG_FILE_FORMAT, if that is set, or else &quot;%!P%Y-%m-%d~%H:%M:%S~%!U~%!p.jsonl&quot;). This is a string in which percent-escape sequences will be replaced as per POSIX::strftime. The following special escape sequences are also replaced: (%!P : Project name followed by a ~, if a project is defined, otherwise empty string) (%!U : the unique test run ID) (%!p : the process ID) (%!S : the number of seconds since local midnight UTC) <p>Can also be set with the following environment variables: &quot;YATH_LOG_FILE_FORMAT&quot;, &quot;TEST2_HARNESS_LOG_FORMAT&quot;</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
