---

title: "pv(1)"
name: "pv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pv/"
description: "pv – monitor and manage the progress of data through a pipe"
---

<p>pv – monitor and manage the progress of data through a pipe</p> <h2>SYNOPSIS</h2>
<p>pv [OPTION]... [FILE]...</p><p>pv [OPTION]... -d|--watchfd PID[:FD]|=NAME|@LISTFILE...</p><p>pv -R|--remote PID [OPTION]...</p><p>pv -Q|--query PID [OPTION]...</p><h2>DESCRIPTION</h2>
<p>Show the progress of data through a pipeline by giving information such as time elapsed, percentage completed (with progress bar), current throughput rate, total data transferred, and ETA. The data flow rate, error handling strategy, buffer size, and cache interaction can all be adjusted.</p>
<p>Each <i>FILE</i> is copied to standard output. With no <i>FILE</i>, or when <i>FILE</i> is “-”, standard input is read.</p>
<p>In “<b>--watchfd</b>” mode, inspect another process and show its progress through the files it has open.</p> <h2>OPTIONS</h2> <h3>Display switches</h3>
<p>If no display switches are specified, <b>pv</b> behaves as if “<b>--progress</b>”, “<b>--timer</b>”, “<b>--eta</b>”, “<b>--rate</b>”, and “<b>--bytes</b>” had been given. Otherwise, only those display types that are explicitly switched on will be shown.</p>
<dl> 
<dt><b>-p, --progress</b></dt> 
<dd>Turn the progress bar on. If any inputs are not files, or are unreadable, and no size was explicitly given with “<b>--size</b>”, the progress bar cannot indicate how close to completion the transfer is, so it will just move left and right to indicate that data is moving - or, with “<b>--gauge</b>”, the bar will indicate the current rate as a percentage of the maximum rate seen so far.</dd> 
<dt><b>-t, --timer</b></dt> 
<dd>Turn the timer on. This will display the total elapsed time that <b>pv</b> has been running for.</dd> 
<dt><b>-e, --eta</b></dt> 
<dd>Turn the ETA countdown on. This will estimate, based on current transfer rates and the total data size, how long it will be before completion. The countdown is prefixed with “ETA”. This option will have no effect if the total data size cannot be determined.</dd> 
<dt><b>-I, --fineta</b></dt> 
<dd>Turn the ETA countdown on, but display the estimated local time at which the transfer will finish, instead of the amount of time remaining. When the estimated time is more than 6 hours in the future, the date is shown as well. The time is prefixed with “FIN” for finish time. As with “<b>--eta</b>”, this option will have no effect if the total data size cannot be determined.</dd> 
<dt><b>-r, --rate</b></dt> 
<dd>Turn the rate counter on. This will display the current rate of data transfer. The rate is shown in square brackets “[]”.</dd> 
<dt><b>-a, --average-rate</b></dt> 
<dd>Turn the average rate counter on. This will display the current average rate of data transfer, over the last 30 seconds by default (see “<b>--average-rate-window</b>”). The average rate is shown in brackets “()”.</dd> 
<dt><b>-b, --bytes</b></dt> 
<dd>Turn the total byte counter on. This will display the total amount of data transferred so far.</dd> 
<dt><b>-T, --buffer-percent</b></dt> 
<dd>Turn on the transfer buffer percentage display. This will show the percentage of the transfer buffer in use. Implies “<b>--no-splice</b>”. The transfer buffer percentage is shown in curly brackets “{}”.</dd> 
<dt><b>-A </b><i>NUM</i><b>, <b>--last-written </b></b><i><b>NUM</b></i></dt> 
<dd>Show the last <i>NUM</i> bytes written. Implies “<b>--no-splice</b>”.</dd> 
<dt><b>-F </b><i>FORMAT</i><b>, <b>--format </b></b><i><b>FORMAT</b></i></dt> 
<dd>Ignore all of the above options and instead use the format string <i>FORMAT</i> to determine the output format. See the <b>FORMATTING</b> section below.</dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>Numeric output. Instead of giving a visual indication of progress, write an integer percentage, one per line, on standard error, suitable for passing to a tool such as <b><a href="/docs/linux/man/1-dialog/">dialog</a></b>(1). Note that “<b>--force</b>” is not required if “<b>--numeric</b>” is being used.</dd>
<dd>Combining “<b>--numeric</b>” with “<b>--bytes</b>” will cause the number of bytes processed so far to be output instead of a percentage. Adding “<b>--line-mode</b>” as well as “<b>--bytes</b>” writes the number of lines instead of bytes or a percentage. Adding “<b>--rate</b>” adds the transfer rate to each output line (if “<b>--bytes</b>” is also in use, the rate comes after the byte/line count). Adding “<b>--timer</b>” prefixes each output line with the elapsed time so far, as a decimal number of seconds.</dd> 
 
<dd>Combining “<b>--numeric</b>” with “<b>--format</b>” allows for custom output. The default format string components for “<b>--numeric</b>” are “<b>%t %b %r %{progress-amount-only}</b>” in that order, each item being active or inactive according to the rules above (so the default with no other options is “<b>%{progress-amount-only}</b>”.</dd></dl>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>No output. Useful if the “<b>--rate-limit</b>” option is being used on its own to limit the transfer rate of a pipe.</dd>
</dl> <h3>Output modifiers</h3>
<dl> 
<dt><b>-8, --bits</b></dt> 
<dd>Use bits instead of bytes for the byte and rate counters. The output suffix will be “b” instead of “B”.</dd> 
<dt><b>-k, --si</b></dt> 
<dd>Display and interpret suffixes as multiples of 1000 rather than the default of 1024. Note that this only takes effect on options after this one, so for consistency, specify this option first.</dd> 
<dt><b>-W, --wait</b></dt> 
<dd>Wait until the first byte has been transferred before showing any progress information or calculating any ETAs. Useful if the program you are piping to or from requires extra information before it starts, such as when piping data into <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) or <b><a href="/docs/linux/man/1-mcrypt/">mcrypt</a></b>(1) which require a passphrase before data can be processed.</dd> 
<dt><b>-D </b><i>SEC</i><b>, <b>--delay-start </b></b><i><b>SEC</b></i></dt> 
<dd>Wait until <i>SEC</i> seconds have passed before showing any progress information, for example in a script where you only want to show a progress bar if it starts taking a long time. The value of <i>SEC</i> can be a decimal such as “0.5”.</dd> 
<dt><b>-s </b><i>SIZE</i><b>, <b>--size </b></b><i><b>SIZE</b></i></dt> 
<dd>Assume the total amount of data to be transferred is <i>SIZE</i> bytes when calculating percentages and ETAs. A suffix of “K”, “M”, “G”, or “T” can be added to denote kibibytes (*1024), mebibytes, gibibytes, tebibytes. If “<b>--si</b>” appears before this option, suffixes will denote kilobytes (*1000), megabytes, and so on instead.</dd>
<dd>If <i>SIZE</i> starts with “<b>@</b>”, the size of file whose name follows the @ will be used; if that is a directory, the size of all files under it will be used, like “<b>du --apparent-size -b</b>”.</dd></dl>
<dl> 
<dt><b>-g, --gauge</b></dt> 
<dd>If the progress bar is shown but the size is not known, then instead of moving the bar left and right to show progress, show the current transfer rate as a percentage of the maximum rate seen so far.</dd> 
<dt><b>-l, --line-mode</b></dt> 
<dd>Instead of counting bytes, count lines (newline characters). The progress bar will only move when a new line is found, and the value passed to “<b>--size</b>” will be interpreted as a line count.</dd>
<dd>If this option is used without “<b>--size</b>”, the &quot;total size&quot; (in this case, total line count) is calculated by reading through all input files once before transfer starts. If any inputs are pipes or non-regular files, or are unreadable, the total size will not be calculated.</dd></dl>
<dl> 
<dt><b>-0, --null</b></dt> 
<dd>Count lines as terminated with a null byte instead of with a newline. This option implies “<b>--line-mode</b>”.</dd> 
<dt><b>-i </b><i>SEC</i><b>, <b>--interval </b></b><i><b>SEC</b></i></dt> 
<dd>Wait <i>SEC</i> seconds between updates. The default is to update every second. The value of <i>SEC</i> can be a decimal such as “0.1”.</dd> 
<dt><b>-m </b><i>SEC</i><b>, <b>--average-rate-window </b></b><i><b>SEC</b></i></dt> 
<dd>Compute current average rate over a <i>SEC</i> seconds window for average rate and ETA calculations. The default is 30 seconds. The value must be an integer.</dd> 
<dt><b>-w </b><i>WIDTH</i><b>, <b>--width </b></b><i><b>WIDTH</b></i></dt> 
<dd>Assume the terminal is <i>WIDTH</i> columns wide, instead of trying to work it out (or assuming 80 if it cannot be guessed). If this option is used, the output width will not be adjusted if the width of the terminal changes while the transfer is running.</dd> 
<dt><b>-H </b><i>HEIGHT</i><b>, <b>--height </b></b><i><b>HEIGHT</b></i></dt> 
<dd>Assume the terminal is <i>HEIGHT</i> rows high, instead of trying to work it out (or assuming 25 if it cannot be guessed). If this option is used, the output height will not be adjusted if the height of the terminal changes while the transfer is running.</dd> 
<dt><b>-N </b><i>NAME</i><b>, <b>--name </b></b><i><b>NAME</b></i></dt> 
<dd>Prefix the output information with <i>NAME</i>. Useful in conjunction with “<b>--cursor</b>” if you have a complicated pipeline and you want to be able to tell different parts of it apart.</dd> 
<dt><b>-u </b><i>STYLE</i><b>, <b>--bar-style </b></b><i><b>STYLE</b></i></dt> 
<dd>Change the default progress bar style shown by “<b>--progress</b>”, or by the “<b>--format</b>” sequences “<b>%{progress}</b>” or “<b>%{progress-bar-only}</b>”, to <i>STYLE</i>. The <i>STYLE</i> can be one of <b>plain</b> (the default), <b>block</b>, <b>granular</b>, or <b>shaded</b>. These styles are described in the <b>FORMATTING</b> section below.</dd> 
<dt><b>-x </b><i>SPEC</i><b>, <b>--extra-display </b></b><i><b>SPEC</b></i></dt> 
<dd>As well as displaying progress to the terminal, also write it to <i>SPEC</i>. The <i>SPEC</i> must start with a comma-separated list of destinations, and can optionally be followed by a colon and a format string. The destinations can be <b>windowtitle</b> or <b>window</b> for the xterm window title, and <b>processtitle</b>, <b>proctitle</b>, <b>process</b>, or <b>proc</b> for the process title displayed by <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1). If a format string is not supplied, the same format is used as for the terminal. For example, “<b>-x 'window,process:%t %b %r'</b>” will show the elapsed time, bytes transferred, and rate, in both the window title and the process title.</dd> 
<dt><b>-v, --stats</b></dt> 
<dd>At the end of the transfer, write an additional line showing the transfer rate minimum, maximum, mean, and standard deviation. The values are always in bytes per second (or bits, with “<b>--bits</b>”).</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force output. Normally, <b>pv</b> will not output any visual display if standard error is not a terminal. This option forces it to do so.</dd> 
<dt><b>-c, --cursor</b></dt> 
<dd>Use cursor positioning escape sequences instead of just using carriage returns. This is useful in conjunction with “<b>--name</b>” if you are using multiple <b>pv</b> invocations in a single pipeline.</dd>
</dl> <h3>Data transfer modifiers</h3>
<dl> 
<dt><b>-o </b><i>FILE</i><b>, <b>--output </b></b><i><b>FILE</b></i></dt> 
<dd>Write data to <i>FILE</i> instead of standard output. If the file already exists, it will be truncated.</dd> 
<dt><b>-L </b><i>RATE</i><b>, <b>--rate-limit </b></b><i><b>RATE</b></i></dt> 
<dd>Limit the transfer to a maximum of <i>RATE</i> bytes per second. The same suffixes as “<b>--size</b>” can be used.</dd> 
<dt><b>-B </b><i>BYTES</i><b>, <b>--buffer-size </b></b><i><b>BYTES</b></i></dt> 
<dd>Use a transfer buffer size of <i>BYTES</i> bytes. The same suffixes as “<b>--size</b>” can be used. The default buffer size is the block size of the input file's filesystem multiplied by 32 (512KiB max), or 400KiB if the block size cannot be determined. This can be useful on platforms like macOS with pipelines that perform better with specific buffer sizes such as 1024. Implies “<b>--no-splice</b>”.</dd> 
<dt><b>-C, --no-splice</b></dt> 
<dd>Never use <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), even if it would normally be possible. The <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) system call is a more efficient way of transferring data from or to a pipe than regular <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2), but means that the transfer buffer may not be used. This prevents “<b>--buffer-percent</b>” and “<b>--last-written</b>” from working, cannot work with “<b>--sparse</b>” or “<b>--discard</b>”, and makes “<b>--buffer-size</b>” redundant, so using any of those options automatically switches on “<b>--no-splice</b>”. Switching on this option results in a small loss of transfer efficiency. It has no effect on systems where <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) is unavailable.</dd> 
<dt><b>-E, --skip-errors</b></dt> 
<dd>Ignore read errors by attempting to skip past the offending sections. The corresponding parts of the output will be null bytes. At first only a few bytes will be skipped, but if there are many errors in a row then the skips will move up to chunks of 512. This is intended to be similar to “<i>dd conv=sync,noerror</i>”.</dd>
<dd>Specify “<b>--skip-errors</b>” twice to only report a read error once per file, instead of reporting each byte range skipped.</dd></dl>
<dl> 
<dt><b>-Z </b><i>BYTES</i><b>, <b>--error-skip-block </b></b><i><b>BYTES</b></i></dt> 
<dd>When ignoring read errors with “<b>--skip-errors</b>”, instead of trying to adaptively skip by reading small amounts and skipping progressively larger sections until a read succeeds, move to the next file block of <i>BYTES</i> bytes as soon as an error occurs. There may still be some shorter skips where the block being skipped coincides with the end of the transfer buffer. The same suffixes as “<b>--size</b>” can be used.</dd>
<dd>This option can only be used with “<b>--skip-errors</b>” and is intended for use when reading from a block device, such as “<b>--skip-errors --error-skip-block 4K</b>” to skip in 4 kibibyte blocks. This will speed up reads from faulty media, at the expense of potentially losing more data.</dd></dl>
<dl> 
<dt><b>-S, --stop-at-size</b></dt> 
<dd>If a size was specified with “<b>--size</b>”, stop transferring data once that many bytes have been written, instead of continuing to the end of input.</dd> 
<dt><b>-Y, --sync</b></dt> 
<dd>After every write operation, synchronise the buffer caches to disk with <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2). This has no effect when the output is a pipe. Using “<b>--sync</b>” may improve the accuracy of the progress bar when writing to a slow disk.</dd> 
<dt><b>-K, --direct-io</b></dt> 
<dd>Set the <b>O_DIRECT</b> flag on all inputs and outputs, if it is available. This will minimise the effect of caches, at the cost of performance. Due to memory alignment requirements, it also may cause read or write failures with an error of “Invalid argument”, especially if reading and writing files across a variety of filesystems in a single <b>pv</b> call. Use this option with caution.</dd> 
<dt><b>-O, --sparse</b></dt> 
<dd>When writing null bytes, try to seek, producing a sparse output file. Implies “<b>--no-splice</b>”. On filesystems without sparse file support, or when the output is not seekable, this option will have no effect other than to turn on “<b>--no-splice</b>”.</dd> 
<dt><b>-X, --discard</b></dt> 
<dd>Instead of transferring input data to standard output, discard it. This is equivalent to redirecting standard output to <i>/dev/null</i>, except that <b><a href="/docs/linux/man/2-write/">write</a></b>(2) is never called. Implies “<b>--no-splice</b>”.</dd> 
<dt><b>-U </b><i>FILE</i><b>, <b>--store-and-forward </b></b><i><b>FILE</b></i></dt> 
<dd>Instead of passing data through immediately, do it in two stages - first read all input and write it to <i>FILE</i>, and then once the input is exhausted, read all of <i>FILE</i> and write it to the output. <i>FILE</i> remains in place afterwards, unless it is “<b>-</b>”, in which case <b>pv</b> creates a temporary file for this purpose, and automatically removes it afterwards.</dd>
<dd>This can be useful if you have a pipeline which generates data (your input) quickly but you don't know the size, and you wish to pass it to some slower process, once all of the input has been generated and you know its size, so you can see its progress. Note that when doing this with relatively small amounts of data, “<b>--no-splice</b>” may be preferable so that pipe buffering doesn't affect the progress display.</dd></dl> <h3>Alternative operating modes</h3>
<dl> 
<dt><b>-d</b>, <b>--watchfd</b> <i>PID</i>[:<i>FD</i>]|=<i>NAME</i>|@<i>LISTFILE</i>...</dt> 
<dd>Instead of transferring data, watch file descriptor <i>FD</i> of process <i>PID</i>, and show its progress. Other data transfer modifiers - and remote control - may not be used with this option.</dd>
<dd>If a <i>PID</i> is specified without an <i>FD</i>, then that process will be watched, and all regular files and block devices it opens will be shown with a progress bar.</dd> 
 
<dd>If a <i>NAME</i> is specified, prefixed with &quot;=&quot;, then processes with that name will be found with <b><a href="/docs/linux/man/1-pgrep/">pgrep</a></b>(1), and as watched described above.</dd> 
 
<dd>If a <i>LISTFILE</i> is specified, prefixed with &quot;@&quot;, the lines in that file will be used as additional arguments.</dd> 
 
<dd>All remaining non-option arguments will also be treated as additional arguments.</dd> 
 
<dd>The <b>pv</b> process will exit when all <i>FD</i>s have either changed to a different file, changed read/write mode, or have closed, and all <i>PID</i>s (without a specific <i>FD</i>) have exited.</dd></dl>
<dl> 
<dt><b>-R </b><i>PID</i><b>, <b>--remote </b></b><i><b>PID</b></i></dt> 
<dd>Remotely control another instance of <b>pv</b> with process ID <i>PID</i>, making it act as though it had been given this instance's command line. For example, if “<b>pv --rate-limit 123K</b>” is running with process ID 9876, then running “<b>pv --remote 9876 --rate-limit 321K</b>” will cause process 9876 to start using a rate limit of 321KiB instead of 123KiB. Note that some options cannot be changed while running, such as “<b>--cursor</b>”, “<b>--line-mode</b>”, “<b>--force</b>”, “<b>--delay-start</b>”, “<b>--skip-errors</b>”, and “<b>--stop-at-size</b>”.</dd> 
<dt><b>-Q </b><i>PID</i><b>, <b>--query </b></b><i><b>PID</b></i></dt> 
<dd>Display the transfer progress of another instance of <b>pv</b> with process ID <i>PID</i>, owned by the same user.</dd>
<dd>Some output modifiers can only be used while querying another process if they match those of that process - such as “<b>--line-mode</b>”, “<b>--null</b>”, and “<b>--average-rate-window</b>”. Data transfer modifiers will have no effect.</dd></dl> <h3>Other options</h3>
<dl> 
<dt><b>-P </b><i>FILE</i><b>, <b>--pidfile </b></b><i><b>FILE</b></i></dt> 
<dd>Save the process ID of <b>pv</b> in <i>FILE</i>. The file will be replaced if it already exists, and will be removed when <b>pv</b> exits. While <b>pv</b> is running, <i>FILE</i> will contain a single number - the process ID of <b>pv</b> - followed by a newline.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a usage message on standard output and exit successfully.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information on standard output and exit successfully.</dd>
</dl> <h2>FORMATTING</h2>
<p>Format strings used by “<b>--format</b>” and “<b>--extra-display</b>” can contain the following sequences:</p>
<dl> 
<dt><b>%p</b>, <b>%{progress}</b></dt> 
<dd>Progress bar (suffixed with a percentage if the size is known). Equivalent to “<b>--progress</b>”. Expands to fill the remaining space unless prefixed by a number to set the width, such as “<b>%20p</b>” or “<b>%20{progress}</b>”.</dd> 
<dt><b>%{progress-bar-only}</b></dt> 
<dd>Progress bar, without any sides, and without any percentage displayed afterwards. Expands to fill the remaining space unless prefixed by a number.</dd> 
<dt><b>%{progress-amount-only}</b></dt> 
<dd>The percentage completion (or maximum rate, with “<b>--gauge</b>” when the size is unknown).</dd> 
<dt><b>%{bar-plain}</b></dt> 
<dd>Progress bar in the standard plain format, without any sides, and without any percentage displayed afterwards. Expands to fill the remaining space unless prefixed by a number.</dd> 
<dt><b>%{bar-block}</b></dt> 
<dd>Progress bar using Unicode full blocks, without any sides, and without any percentage displayed afterwards. Expands to fill the remaining space unless prefixed by a number. If UTF-8 output is not available, the plain format is used.</dd> 
<dt><b>%{bar-granular}</b></dt> 
<dd>Progress bar using Unicode full blocks, and 1/8th blocks for partial fills, providing a more granular display. Like the other “%{bar}” strings this shows the bar without any sides, and without any percentage displayed afterwards, and expands to fill the remaining space unless prefixed by a number. If UTF-8 output is not available, the plain format is used.</dd> 
<dt><b>%{bar-shaded}</b></dt> 
<dd>Progress bar using Unicode full blocks and shade characters - dark and medium shade are used for partial fills, and the light shade is used for the background. Like the other “%{bar}” strings this shows the bar without any sides, and without any percentage displayed afterwards, and expands to fill the remaining space unless prefixed by a number. If UTF-8 output is not available, the plain format is used.</dd> 
<dt><b>%t</b>, <b>%{timer}</b></dt> 
<dd>Elapsed time. Equivalent to “<b>--timer</b>”.</dd> 
<dt><b>%e</b>, <b>%{eta}</b></dt> 
<dd>ETA as time remaining. Equivalent to “<b>--eta</b>”.</dd> 
<dt><b>%I</b>, <b>%{fineta}</b></dt> 
<dd>ETA as local time at which the transfer will finish. Equivalent to “<b>--fineta</b>”.</dd> 
<dt><b>%r</b>, <b>%{rate}</b></dt> 
<dd>Current data transfer rate. Equivalent to “<b>--rate</b>”.</dd> 
<dt><b>%a</b>, <b>%{average-rate}</b></dt> 
<dd>Average data transfer rate. Equivalent to “<b>--average-rate</b>”.</dd> 
<dt><b>%b</b>, <b>%{bytes}</b>, <b>%{transferred}</b></dt> 
<dd>Bytes transferred so far (or lines if “<b>--line-mode</b>” was specified). Equivalent to “<b>--bytes</b>”. If “<b>--bits</b>” was specified, “<b>%b</b>” shows the bits transferred so far, not bytes.</dd> 
<dt><b>%T</b>, <b>%{buffer-percent}</b></dt> 
<dd>Percentage of the transfer buffer in use. Equivalent to “<b>--buffer-percent</b>”. Displays “{----}” if the transfer is being done with <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), since splicing to or from pipes does not use the buffer.</dd> 
<dt><b>%nA</b>, <b>%n{last-written}</b></dt> 
<dd>Show the last <i>n</i> bytes written (for example, “<b>%16A</b>” shows the last 16 bytes). Shows only dots if the transfer is being done with <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), since splicing to or from pipes does not use the buffer.</dd> 
<dt><b>%nL</b>, <b>%n{previous-line}</b></dt> 
<dd>Show the first <i>n</i> bytes of the most recently written line (for example, “<b>%40L</b>” shows the first 40 bytes). If no <i>n</i> is given, then this expands to fill the available space. Shows only spaces if the transfer is being done with <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2).</dd> 
<dt><b>%N</b>, <b>%{name}</b></dt> 
<dd>Show the name prefix given by “<b>--name</b>”. Padded to 9 characters with spaces, and suffixed with “:”.</dd> 
<dt><b>%{sgr:colour,...}</b></dt> 
<dd>Emit ECMA-48 SGR (Select Graphic Rendition) codes if the terminal supports colours, where <i>colour,...</i> is a comma-separated list of any of the keywords below, or the numeric values from <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4). If colour support is not available, nothing is emitted.</dd>
<dd>Supported keywords are: <b>reset</b> or <b>none</b>, <b>black</b>, <b>red</b>, <b>green</b>, <b>brown</b> or <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b>, <b>fg-black</b>, <b>fg-red</b>, <b>fg-green</b>, <b>fg-brown</b> or <b>fg-yellow</b>, <b>fg-blue</b>, <b>fg-magenta</b>, <b>fg-cyan</b>, <b>fg-white</b>, <b>fg-default</b>, <b>bg-black</b>, <b>bg-red</b>, <b>bg-green</b>, <b>bg-brown</b> or <b>bg-yellow</b>, <b>bg-blue</b>, <b>bg-magenta</b>, <b>bg-cyan</b>, <b>bg-white</b>, <b>bg-default</b>, <b>bold</b>, <b>dim</b>, <b>italic</b>, <b>underscore</b> or <b>underline</b>, <b>blink</b>, <b>reverse</b>, <b>no-bold</b> or <b>no-dim</b>, <b>no-italic</b>, <b>no-underscore</b> or <b>no-underline</b>, <b>no-blink</b>, <b>no-reverse</b>.</dd> 
 
<dd>With colours, the optional &quot;fg-&quot; prefix indicates foreground; a prefix of &quot;bg-&quot; indicates background.</dd> 
 
<dd>For example, “<b>%{sgr:green,bold}TEXT%{sgr:reset}</b>“ will make <i>TEXT</i> bold green on supported terminals.</dd></dl>
<dl> 
<dt><b>%%</b></dt> 
<dd>A single “%”.</dd>
</dl>
<p>Any other contents are reproduced in the progress display as-is.</p>
<p>The format string equivalent of the default display switches is “<b>%b %t %r %p %e</b>”.</p> <h2>EXAMPLES</h2>
<p>Some suggested common switch combinations:</p>
<dl> 
<dt><b>pv -ptebar</b></dt> 
<dd>Show a progress bar, elapsed time, estimated completion time, byte counter, average rate, and current rate.</dd> 
<dt><b>pv -betlap</b></dt> 
<dd>Show a progress bar, elapsed time, estimated completion time, line counter, and average rate, counting lines instead of bytes.</dd> 
<dt><b>pv -btrpg</b></dt> 
<dd>Show the amount transferred, elapsed time, current rate, and a gauge showing the current rate as a percentage of the maximum rate seen - useful in a pipeline where the total size is unknown. (If the size <i>is</i> known, these options will show the percentage completion instead of the rate gauge).</dd> 
<dt><b>pv -t</b></dt> 
<dd>Show only the elapsed time - useful as a simple timer, such as “<b>sleep 10m | pv -t</b>”.</dd> 
<dt><b>pv -pterb</b></dt> 
<dd>The default behaviour: progress bar, elapsed time, estimated completion time, current rate, and byte counter.</dd>
</dl>
<p>On macOS, it may be useful to specify “<b>--buffer-size 1024</b>” in a pipeline, as this may improve performance.</p>
<p>To watch how quickly a file is transferred using <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1):</p>

<pre>pv file | nc -w 1 somewhere.com 3000
</pre><p>A similar example, transferring a file from another process and passing the expected size to <b>pv</b>:</p>

<pre>cat file | pv --size 12345 | nc -w 1 somewhere.com 3000
</pre><p>To watch the progress of creating a tar.gz archive:</p>

<pre>tar cf - directory/ \
| pv --size $(du -sb directory/ | awk '{print $1}') \
| gzip -9 \
&gt; out.tar.gz
</pre><p>An alternative way of doing the same thing:</p>

<pre>tar cf - directory/ \
| pv --size @directory/ \
| gzip -9 \
&gt; out.tar.gz
</pre><p>Taking an image of a disk, skipping errors:</p>

<pre>pv -EE /dev/your/disk/device &gt; disk-image.img
</pre><p>Writing an image back to a disk:</p>

<pre>pv disk-image.img &gt; /dev/your/disk/device
</pre><p>Zeroing a disk:</p>

<pre>pv &lt; /dev/zero &gt; /dev/your/disk/device
</pre><p>Note that if the input size cannot be calculated, and the output is a block device, then the size of the block device will be used and <b>pv</b> will automatically stop at that size as if “<b>--stop-at-size</b>” had been given.</p>
<p>(Linux and macOS only): Watching file descriptor 3 opened by another process 1234:</p>

<pre>pv --watchfd 1234:3
</pre><p>(Linux and macOS only): Watching all file descriptors used by process 1234:</p>

<pre>pv --watchfd 1234
</pre><p>Rate-limiting the transfer between two processes in a pipeline, with no display:</p>

<pre>producer | pv --quiet --rate-limit 1M | consumer
</pre><p>Sending logs to a processing script, showing the most recent line as part of the progress display:</p>

<pre>pv --format '%a %p : %L' big.log | processing-script
</pre><p>Showing progress as lines of JSON data:</p>

<pre>pv --numeric --format '{&quot;elapsed&quot;:%t,&quot;bytes&quot;:%b,&quot;rate&quot;:%r,&quot;percentage&quot;:%{progress-amount-only}}' big.log | processing-script
</pre><h2>EXIT STATUS</h2>
<p>An exit status of 1 indicates a problem with the “<b>--remote</b>”, “<b>--query</b>”, or “<b>--pidfile</b>” options.</p>
<p>Any other exit status is a bitmask of the following:</p>
<dl> 
<dt> <b>2</b></dt> 
<dd>One or more files could not be accessed, <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)ed, or opened.</dd> 
<dt> <b>4</b></dt> 
<dd>An input file was the same as the output file.</dd> 
<dt> <b>8</b></dt> 
<dd>Internal error with closing a file or moving to the next file.</dd> 
<dt> <b>16</b></dt> 
<dd>There was an error while transferring data from one or more input files.</dd> 
<dt> <b>32</b></dt> 
<dd>A signal was caught that caused an early exit.</dd> 
<dt> <b>64</b></dt> 
<dd>Memory allocation failed.</dd>
</dl>
<p>A zero exit status indicates no problems.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables may affect <b>pv</b>:</p>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The current user's home directory. This may be used by “<b>--remote</b>” and “<b>--query</b>” to exchange messages between <b>pv</b> instances: if the <i>/run/user/UID/</i> directory does not exist (where <i>UID</i> is the current user ID), then <i>$HOME/.pv/</i> will be used instead.</dd> 
<dt><b>TMPDIR</b>, <b>TMP</b></dt> 
<dd>The directory to create per-tty lock files for the terminal when using “<b>--cursor</b>”. If <b>TMPDIR</b> is set to a non-empty value, it is the directory under which lock files are created. Otherwise, <b>TMP</b> is used. If neither are set, then <i>/tmp</i> is used.</dd>
</dl> <h2>NOTES</h2>
<p>In some versions of <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) and <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1), the construct “<b>&lt;(pv filename)</b>” will not output any progress to the terminal when run from an interactive shell, due to the subprocess being run in a separate process group from the one that owns the terminal. In these cases, use “<b>--force</b>”.</p>
<p>If <b>pv</b> is used in a pipeline in <b>zsh</b> version 5.8, and the last command in the pipeline is based on shell builtins, <b>zsh</b> takes control of the terminal away from <b>pv</b>, preventing progress from being displayed. For example, this will produce no progress bar:</p>

<pre>pv InputFile | { while read -r line; do sleep 0.1; done; }
</pre><p>To work around this, put the last commands of the pipeline in normal brackets to force the use of a subshell:</p>

<pre>pv InputFile | ( while read -r line; do sleep 0.1; done; )
</pre><p>Refer to <a href="https://codeberg.org/ivarch/pv/issues/105">issue #105</a> for full details.</p>
<p>The “<b>--remote</b>” and “<b>--query</b>” options require that either <i>/run/user/&lt;uid&gt;/</i> or <i>$HOME/</i> can be written to, for inter-process communication.</p>
<p>The “<b>--size</b>” option has no effect if used with “<b>--watchfd</b> <i>PID</i>” to watch all file descriptors of a process, but will work with “<b>--watchfd</b> <i>PID</i>:<i>FD</i>” to watch a single file descriptor.</p>
<p>If the input size cannot be calculated, and the output is a block device, then <b>pv</b> will read the output device's size, use that as if it had been passed to “<b>--size</b>”, and activate “<b>--stop-at-size</b>”.</p>
<p>The “<b>%nA</b>” and “<b>%nL</b>” format sequences may not be effective with small input files, and “<b>%nL</b>” may be a few lines out due to buffering within the pipeline itself.</p>
<p>Numbers passed to “<b>--size</b>”, “<b>--rate-limit</b>”, “<b>--buffer-size</b>”, and “<b>--error-skip-block</b>” may all be expressed as decimals if followed by a suffix, so for example “<i>--size 1.5G</i>” is equivalent to “<i>--size 1536M</i>”.</p>
<p>Numbers passed to “<b>--interval</b>” and “<b>--delay-start</b>” may be integers or decimals, but may not have a suffix.</p>
<p>Numbers passed to “<b>--last-written</b>”, “<b>--width</b>”, “<b>--height</b>”, “<b>--average-rate-window</b>”, “<b>--remote</b>”, and “<b>--query</b>” must be integers with no suffix.</p>
<p>When “<b>--sparse</b>” is in effect and output is being written to a file, that file may look like it has stopped growing if inspected with <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) while null bytes are being written, even though <b>pv</b> still reports progress. This is because of the way sparse output is achieved, and the file will be the correct size when the transfer ends.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs or feature requests via the issue tracker linked from the <a href="https://ivarch.com/p/pv"><b>pv</b> home page</a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2) (for <b>O_DIRECT</b>), <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2008, 2010, 2012-2015, 2017, 2021, 2023-2026 Andrew Wood.</p>
<p>License GPLv3+: <a href="https://www.gnu.org/licenses/gpl-3.0.html">GNU GPL version 3 or later</a>.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Please see the package's ACKNOWLEDGEMENTS file for a complete list of contributors.</p>
