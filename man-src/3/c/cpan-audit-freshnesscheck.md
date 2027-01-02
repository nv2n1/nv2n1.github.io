---
title: "CPAN::Audit::FreshnessCheck(3)"
name: "cpan-audit-freshnesscheck"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-audit-freshnesscheck/"
description: "CPAN::Audit::Freshness – check freshness of CPAN::Audit::DB"
---

<p>CPAN::Audit::Freshness – check freshness of CPAN::Audit::DB</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPAN::Audit::Freshness;
    # from the command-line, with default threshold
    % perl -MCPAN::Audit::Freshness cpan-audit
    # from the command-line, with specified threshold of 5 days
    % perl -MCPAN::Audit::Freshness=5 cpan-audit
    % env CPAN_AUDIT_FRESH_DAYS=30 perl -MCPAN::Audit::Freshness cpan-audit</code></pre><h2>DESCRIPTION</h2>
<p>When loaded, this module outputs a warning if it thinks the version of CPANSA::DB is too old. It does this by comparing the version of that module, which is date-based, with the current time. The default threshold is 30 days, although you can set the value of &quot;CPAN_AUDIT_FRESH_DAYS&quot;.</p>
<p>This previously checked the deprecated CPAN::Audit::DB module, but there is no version of that module that is fresh where CPANSA::DB isn't present.</p>
<p>There is no other functionality for this module.</p> <h2>LICENSE</h2>
<p>This library is under the Artistic License 2.0.</p> <h2>AUTHOR</h2>
<p>Copyright © 2022-2026, brian d foy, <i>&lt;briandfoy@pobox.com&gt;</i></p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 41:</dt> 
<dd>Non-ASCII character seen before =encoding in '©'. Assuming UTF-8</dd>
</dl>
