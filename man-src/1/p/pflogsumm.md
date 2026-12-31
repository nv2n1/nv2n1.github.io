---

title: "pflogsumm(1)"
name: "pflogsumm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pflogsumm/"
description: "pflogsumm – Produce Postfix MTA logfile summary"
---

<p>pflogsumm – Produce Postfix MTA logfile summary</p>
<p>Copyright (C) 1998-2026 by James S. Seymour, Release 1.2.1</p> <h2>SYNOPSIS pflogsumm [--config &lt;file&gt;] [--bounce-detail &lt;cnt&gt;] [--colwidth &lt;n&gt;] [-d|--date-range &lt;date [range]&gt;] [--deferral-detail &lt;cnt&gt;] [--detail &lt;cnt&gt;] [--dow0mon] [-e|--extended-detail] [--expired-detail &lt;cnt&gt;] [-h|--host-cnt &lt;cnt&gt;] [-i|--ignore-case] [--iso-date-time] [-m|--uucp-mung] [--mailq] [--no-no-msg-size] [--problems-first] [--pscrn-detail &lt;cnt&gt;] [--pscrn-stats] [-q|--quiet] [--rej-add-from] [--rej-add-to] [--reject-detail &lt;cnt&gt;] [--smtpd-stats] [--srs-mung] [--ssl-tls-stats] [--syslog-name &lt;string&gt;] [-u|--user-cnt &lt;cnt&gt;] [--unprocd-file &lt;filename&gt;] [--use-orig-to] [--verbose-msg-detail] [--verp-mung [n]] [--warning-detail &lt;cnt&gt;] [-x|--debug &lt;file&gt;] [--zero-fill] [file1 [filen]]</h2>
<pre>    pflogsumm --[dump-config|help|version]
    Note: Where both long- and short-form options exist only the
    latter are shown above. See man page for long-form equivalents.
    If no file(s) specified, reads from stdin.  Output is to stdout. Errors
    to stderr.
</pre> <h2>DESCRIPTION</h2>
<pre>    Pflogsumm is a log analyzer/summarizer for the Postfix MTA.  It is
    designed to provide an over-view of Postfix activity, with just enough
    detail to give the administrator a &quot;heads up&quot; for potential trouble
    spots.
    
    Pflogsumm generates summaries and, in some cases, detailed reports of
    mail server traffic volumes, rejected and bounced email, and server
    warnings, errors and panics.
</pre> <h2>OPTIONS</h2>
<pre>    --bounce-detail &lt;cnt&gt;
                   Limit detailed bounce reports to the top &lt;cnt&gt;.  0
                   to suppress entirely.
    --config &lt;config file&gt;
                   Path to a configuration file containing pflogsumm
                   options.
                   Supports all standard command-line options (without the
                   leading &quot;-&quot; or &quot;--&quot;). Options like &quot;config&quot;, &quot;dump-config&quot;,
                   &quot;help&quot;, and &quot;version&quot; technically work here, too, though
                   they're not particularly useful in this context.
                   Command-line arguments override config file values except
                   for boolean options.
    --colwidth &lt;n&gt;
                    Maximum report output width.  Default is 80 columns.
                    0 = unlimited.
                    N.B.: --verbose-msg-detail overrides
    -d &lt;arg&gt;
    --date-range &lt;arg&gt;
                    Limits the report to the specified date or range.
                    Accepted values:
                        today
                        yesterday
                        &quot;this week&quot; / &quot;last week&quot;
                        &quot;this month&quot; / &quot;last month&quot;
                        YYYY-MM[-DD]
                        &quot;YYYY-MM[-DD] YYYY-MM[-DD]&quot;
                    These options do what they suggest, with one
                    important caveat:
                        ISO 8601 / RFC 3339-style dates and ranges may
                        not yield accurate results when used with
                        traditional log formats lacking year information
                        (&quot;month day-of-month&quot;).
                        In such cases, pflogsumm assumes log entries
                        are from the current year. For example, if the
                        current month is April and a log contains &quot;Apr
                        NN&quot; entries from the previous year, they will
                        be interpreted as from the *current* April.
                        As such, date-based filtering is only reliable
                        for entries less than ~365 days old for
                        old-/traditional-style logfiles.
                    Arguments containing spaces must be quoted!
                    This/last week/month arguments can take underscores,
                    rather than spaces, to avoid quoting: E.g.:
                         --date-range last_week
                    ISO 8601/RFC 3339 date ranges may optionally use a
                    hyphen or the word &quot;to&quot; for readability. E.g.:
                        &quot;2025-08-01 to 2025-08-08&quot;
                    If an optional day (DD) is omitted, the range becomes
                    the full month. E.g.:
                        2025-08 == 2025-08-01 through 2025-08-31
                        &quot;2025-07 - 2025-08&quot; == 2025-07-01 - 2025-08-31
    --debug &lt;file&gt;
                   Enable debugging to &lt;file&gt;
                   See Also: -x
    --dow0mon
                   First day of the week is Monday, rather than Sunday.
                   (Used only for this/last week calculations.)
    --deferral-detail &lt;cnt&gt;
                   Limit detailed deferral reports to the top &lt;cnt&gt;.  0
                   to suppress entirely.
    --detail &lt;cnt&gt;
                   Sets all --*-detail, -h and -u to &lt;cnt&gt;.  Is
                   over-ridden by individual settings.  --detail 0
                   suppresses *all* detail.
    --dump-config
                   Dump the config to STDOUT and exit.
                   This can be used as both a debugging aid and as a way
                   to develop your first config file. For the latter:
                   Simply run your usual pflogsumm command line, adding
                   --dump-config to it, and redirect STDOUT to a file.
                   To make it cleaner: Remove unset configs:
                    pflogsumm --dump-config &lt;add'l args&gt; |grep -v ' = $'
    --expired-detail &lt;cnt&gt;
                   Limit detailed message queue time expired reports to
                   the top &lt;cnt&gt;.  0 to suppress entirely.
    -e
    --extended-detail
                   Extended (extreme? excessive?) detail
                   Emit detailed reports.  At present, this includes
                   only a per-message report, sorted by sender domain,
                   then user-in-domain, then by queue i.d.
                   WARNING: the data built to generate this report can
                   quickly consume very large amounts of memory if a
                   lot of log entries are processed!
    -h &lt;cnt&gt;
    --host-cnt &lt;cnt&gt;
                   top &lt;cnt&gt; to display in host/domain reports.
                   0 = none.
                   See also: &quot;-u&quot; and &quot;--*-detail&quot; options for further
                             report-limiting options.
    --help         Emit short usage message and bail out.
    
                   (By happy coincidence, &quot;-h&quot; alone does much the same,
                   being as it requires a numeric argument :-).  Yeah, I
                   know: lame.)
    -i
    --ignore-case
                   Handle complete email address in a case-insensitive
                   manner.
                   
                   Normally pflogsumm lower-cases only the host and
                   domain parts, leaving the user part alone.  This
                   option causes the entire email address to be lower-
                   cased.
    --iso-date-time
                   For summaries that contain date or time information,
                   use ISO 8601 standard formats (CCYY-MM-DD and HH:MM),
                   rather than &quot;Mon DD CCYY&quot; and &quot;HHMM&quot;.
    -m             modify (mung?) UUCP-style bang-paths
                   This is for use when you have a mix of Internet-style
                   domain addresses and UUCP-style bang-paths in the log.
                   Upstream UUCP feeds sometimes mung Internet domain
                   style address into bang-paths.  This option can
                   sometimes undo the &quot;damage&quot;.  For example:
                   &quot;somehost.dom!username@foo&quot; (where &quot;foo&quot; is the next
                   host upstream and &quot;somehost.dom&quot; was whence the email
                   originated) will get converted to
                   &quot;foo!username@somehost.dom&quot;.  This also affects the
                   extended detail report (-e), to help ensure that by-
                    domain-by-name sorting is more accurate.
                    See also: --uucp-mung
    --mailq        Run &quot;mailq&quot; command at end of report.
    
                   Merely a convenience feature.  (Assumes that &quot;mailq&quot;
                   is in $PATH.  See &quot;$mailqCmd&quot; variable to path thisi
                   if desired.)
    --no-no-msg-size
                    Do not emit report on &quot;Messages with no size data&quot;.
                    Message size is reported only by the queue manager.
                    The message may be delivered long-enough after the
                    (last) qmgr log entry that the information is not in
                    the log(s) processed by a particular run of
                    pflogsumm.  This throws off &quot;Recipients by message
                    size&quot; and the total for &quot;bytes delivered.&quot; These are
                    normally reported by pflogsumm as &quot;Messages with no
                    size data.&quot;
    --problems-first
                   Emit &quot;problems&quot; reports (bounces, defers, warnings,
                   etc.) before &quot;normal&quot; stats.
    --pscrn-detail &lt;cnt&gt;
                   Limit postscreen detail reporting to top &lt;cnt&gt; lines of
                   each event. 0 to suppress entirely.
                   Note: Postscreen rejects are collected and reported
                   in any event.
    --pscrn-stats
                   Collect and emit postscreen summary stats.
                   Note: Postscreen rejects are collected and reported
                   in any event.
    --rej-add-from
                   For those reject reports that list IP addresses or
                   host/domain names: append the email from address to
                   each listing.  (Does not apply to &quot;Improper use of
                   SMTP command pipelining&quot; report.)
    -q
    --quiet
                   quiet - don't print headings for empty reports
    
                   note: headings for warning, fatal, and &quot;master&quot;
                   messages will always be printed.
    --rej-add-to
                   For sender reject reports: Add the intended recipient
                   address.
    --reject-detail &lt;cnt&gt;
                   Limit detailed smtpd reject, warn, hold and discard
                   reports to the top &lt;cnt&gt;.  0 to suppress entirely.
    --smtp-detail &lt;cnt&gt;
                   Deprecated
    --smtpd-stats
                   Generate smtpd connection statistics.
                   The &quot;per-day&quot; report is not generated for single-day
                   reports.  For multiple-day reports: &quot;per-hour&quot; numbers
                   are daily averages (reflected in the report heading).
    --smtpd-warning-detail &lt;cnt&gt;
                   Deprecated. Use --warning-detail instead.
                   Limit detailed smtpd warnings reports to the top &lt;cnt&gt;.
                   0 to suppress entirely.
    --srs-mung
                   Undo SRS address munging.
                   If your postfix install has an SRS plugin running, many
                   addresses in the report will contain the SRS-formatted
                   email addresses, also for non-local addresses (f.i.
                   senders). This option will try to undo the &quot;damage&quot;.
                   Addresses of the form:
                     SRS0=A6cv=PT=sender.example.com=support@srs.example.net
                   will be reformatted to their original value:
                     support@sender.example.com
    --syslog-name=name
                   Set syslog-name to look for for Postfix log entries.
                   By default, pflogsumm looks for entries in logfiles
                   with a syslog name of &quot;postfix,&quot; the default.
                   If you've set a non-default &quot;syslog_name&quot; parameter
                   in your Postfix configuration, use this option to
                   tell pflogsumm what that is.
                   See the discussion about the use of this option under
                   &quot;NOTES,&quot; below.
    --ssl-tls-stats
                   Report SMTP TLS statistics and SMTPD SSL/TLS errors.
    -u &lt;cnt&gt;
    --user-cnt &lt;cnt&gt;
                  top &lt;cnt&gt; to display in user reports. 0 == none.
                  See also: &quot;-h&quot; and &quot;--*-detail&quot; options for further
                  report-limiting options.
    --unprocd-file &lt;filename&gt;
                  Emit unprocessed logfile lines to file &lt;filename&gt;
    --use-orig-to
                  Where &quot;orig_to&quot; fields are found, report that in place
                  of the &quot;to&quot; address.
    --uucp-mung
                   modify (mung?) UUCP-style bang-paths
                   See also: -m
    --verbose-msg-detail
                   For the message deferral, bounce and reject summaries:
                   display the full &quot;reason&quot;, rather than a truncated one.
                   Note: this can result in quite long lines in the report.
    --verp-mung [n]
                   If n = 1 or is not provided, perform basic &quot;VERP&quot;
                   address munging, converting sender addresses of the form
                      &quot;list-return-NN-someuser=some.dom@host.sender.dom&quot;
                    to
                      &quot;list-return-ID-someuser=some.dom@host.sender.dom&quot;
                   In other words: replace the numeric value with &quot;ID&quot;.
                   If n = 2, the munging is more &quot;aggressive&quot;, converting the
                   address to something like:
                        &quot;list-return@host.sender.dom&quot;
                   See &quot;NOTES&quot; regarding this option.
    --version      Print program name and version and bail out.
    --warning-detail &lt;cnt&gt;
                   Limit detailed warnings reports to the top &lt;cnt&gt;.
                   0 to suppress entirely.
    -x &lt;file&gt;      Enable debugging to &lt;file&gt;
                   See Also: --debug
    --zero-fill    &quot;Zero-fill&quot; certain arrays so reports come out with
                   data in columns that that might otherwise be blank.
</pre> <h2>RETURN VALUE</h2>
<pre>    Pflogsumm doesn't return anything of interest to the shell.
</pre> <h2>ERRORS</h2>
<pre>    Error messages are emitted to stderr.
</pre> <h2>EXAMPLES</h2>
<pre>    Produce a report of previous day's activities:
        pflogsumm -d yesterday /var/log/maillog
    A report of prior week's activities:
        pflogsumm -d last_week /var/log/maillog.0
    What's happened so far today:
        pflogsumm -d today /var/log/maillog
    Crontab entry to generate a report of the previous day's activity
    at 10 minutes after midnight:
        10 0 * * * /usr/local/sbin/pflogsumm -d yesterday /var/log/maillog
          2&gt;&amp;1 |/usr/bin/mailx -s &quot;`uname -n` daily mail stats&quot; postmaster
    Crontab entry to generate a report for the prior week's activity.
        10 4 * * 0 /usr/local/sbin/pflogsumm -d &quot;last week&quot; /var/log/maillog.0
          2&gt;&amp;1 |/usr/bin/mailx -s &quot;`uname -n` weekly mail stats&quot; postmaster
    (The two crontab examples, above, must actually be a single line
     each.  They're broken-up into two-or-more lines due to page
     formatting issues.)
    Using a config file:
        pflogsumm --config /usr/local/etc/pflogusmm/daily.conf
    Using a config file, overriding a config file options on the command
    line:
        pflogsumm --config /usr/local/etc/pflogsumm/daily.conf
          --detail 30
        This would override *all* detail settings in the config
        file, setting them all to 30.
        pflogsumm --config /usr/local/etc/pflogsumm/daily.conf
          --detail 30 --host-cnt 10
        This would override all detail settings in the config
        file, setting them all to 30, with the global detail
        setting in turn being overridden to 10 for host count.
</pre> <h2>SEE ALSO</h2>
<pre>    pffrombyto, pftobyfrom
    The pflogsumm FAQ: pflogsumm-faq.txt.
</pre> <h2>NOTES</h2>
<pre>    Some options, such as date range, have both short-form and
    long-form names. In the interest of brevity, only the
    short-form options are shown in the SYNOPSIS and in 
    pflogsumm's &quot;help&quot; output.
    Pflogsumm makes no attempt to catch/parse non-Postfix log
    entries.  Unless it has &quot;postfix/&quot; in the log entry, it will be
    ignored.
    It's important that the logs are presented to pflogsumm in
    chronological order so that message sizes are available when
    needed.
    For display purposes: integer values are munged into &quot;kilo&quot; and
    &quot;mega&quot; notation as they exceed certain values.  I chose the
    admittedly arbitrary boundaries of 512k and 512m as the points at
    which to do this--my thinking being 512x was the largest number
    (of digits) that most folks can comfortably grok at-a-glance.
    These are &quot;computer&quot; &quot;k&quot; and &quot;m&quot;, not 1000 and 1,000,000.  You
    can easily change all of this with some constants near the
    beginning of the program.
    &quot;Items-per-day&quot; reports are not generated for single-day
    reports.  For multiple-day reports: &quot;Items-per-hour&quot; numbers are
    daily averages (reflected in the report headings).
    Message rejects, reject warnings, holds and discards are all
    reported under the &quot;rejects&quot; column for the Per-Hour and Per-Day
    traffic summaries.
    Verp munging may not always result in correct address and
    address-count reduction.
    Verp munging is always in a state of experimentation.  The use
    of this option may result in inaccurate statistics with regards
    to the &quot;senders&quot; count.
    UUCP-style bang-path handling needs more work.  Particularly if
    Postfix is not being run with &quot;swap_bangpath = yes&quot; and/or *is* being
    run with &quot;append_dot_mydomain = yes&quot;, the detailed by-message report
    may not be sorted correctly by-domain-by-user.  (Also depends on
    upstream MTA, I suspect.)
    The &quot;percent rejected&quot; and &quot;percent discarded&quot; figures are only
    approximations.  They are calculated as follows (example is for
    &quot;percent rejected&quot;):
        percent rejected =
        
            (rejected / (delivered + rejected + discarded)) * 100
    There are some issues with the use of --syslog-name.  The problem is
    that, even with Postfix' $syslog_name set, it will sometimes still
    log things with &quot;postfix&quot; as the syslog_name.  This is noted in
    /etc/postfix/sample-misc.cf:
        # Beware: a non-default syslog_name setting takes effect only
        # after process initialization. Some initialization errors will be
        # logged with the default name, especially errors while parsing
        # the command line and errors while accessing the Postfix main.cf
        # configuration file.
    As a consequence, pflogsumm must always look for &quot;postfix,&quot; in logs,
    as well as whatever is supplied for syslog_name.
    Where this becomes an issue is where people are running two or more
    instances of Postfix, logging to the same file.  In such a case:
        . Neither instance may use the default &quot;postfix&quot; syslog name
          and...
        . Log entries that fall victim to what's described in
          sample-misc.cf will be reported under &quot;postfix&quot;, so that if
          you're running pflogsumm twice, once for each syslog_name, such
          log entries will show up in each report.
    The Pflogsumm Home Page is at:
        http://jimsun.LinxNet.com/postfix_contrib.html
</pre> <h2>REQUIREMENTS</h2>
<pre>    Requires Perl 5.10, minimum, and Date::Calc
    For --config, Pflogsumm requires the Config::Simple module.
    Both of the above can be obtained from CPAN at http://www.perl.com
    or from your distro's repository.
    Pflogsumm is currently written and tested under Perl 5.38.
    As of version 19990413-02, pflogsumm worked with Perl 5.003, but
    future compatibility is not guaranteed.
</pre> <h2>LICENSE</h2>
<pre>    This program is free software; you can redistribute it and/or
    modify it under the terms of the GNU General Public License
    as published by the Free Software Foundation; either version 2
    of the License, or (at your option) any later version.
    
    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    
    You may have received a copy of the GNU General Public License
    along with this program; if not, write to the Free Software
    Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA  02111-1307,
    USA.
    
    An on-line copy of the GNU General Public License can be found
    http://www.fsf.org/copyleft/gpl.html.
</pre>
