---
title: "Mail::DMARC::Report::Aggregate(3)"
name: "mail-dmarc-report-aggregate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report-aggregate/"
description: "Mail::DMARC::Report::Aggregate – aggregate report object"
---

<p>Mail::DMARC::Report::Aggregate – aggregate report object</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>DESCRIPTION</h2>
<p>This class is used as the canonization of an aggregate report.</p>
<p>When reports are received, the XML is parsed into an Aggregate object, which then gets passed to the Report::Store and saved. When sending DMARC reports, data is extracted from the Store as an Aggregate object, exported as XML, and sent.</p> <h2>2013 Draft Description</h2>
<p>AGGREGATE REPORTS</p>
<p>The report SHOULD include the following data:</p>

<pre>   o  Enough information for the report consumer to re-calculate DMARC
      disposition based on the published policy, message disposition, and
      SPF, DKIM, and identifier alignment results. {R12}
   o  Data for each sender subdomain separately from mail from the
      sender's organizational domain, even if no subdomain policy is
      applied. {R13}
   o  Sending and receiving domains {R17}
   o  The policy requested by the Domain Owner and the policy actually
      applied (if different) {R18}
   o  The number of successful authentications {R19}
   o  The counts of messages based on all messages received even if
      their delivery is ultimately blocked by other filtering agents {R20}
</pre>
<p>Aggregate reports are most useful when they all cover a common time period. By contrast, correlation of these reports from multiple generators when they cover incongruous time periods is difficult or impossible. Report generators SHOULD, wherever possible, adhere to hour boundaries for the reporting period they are using. For example, starting a per-day report at 00:00; starting per-hour reports at 00:00, 01:00, 02:00; et cetera. Report Generators using a 24-hour report period are strongly encouraged to begin that period at 00:00 UTC, regardless of local timezone or time of report production, in order to facilitate correlation.</p> <h2>Report Structure</h2>
<p>This is a translation of the XML report format in the 2013 Draft, converted to perl data structures.</p>

<pre>   feedback =&gt; {
      version          =&gt; 1.0,  # decimal
      report_metadata  =&gt; {                # info about DMARC reporter
          report_id          =&gt; string
          org_name           =&gt; 'Art Farm',
          email              =&gt; 'no-reply@theartfarm.com',
          extra_contact_info =&gt; string     # min 0
          date_range         =&gt; {
              begin          =&gt; epoch time,
              end            =&gt; epoch time,
          },
          error              =&gt; string,   # min 0, max unbounded
      },
      policy_published =&gt; {
          domain =&gt;   string
          adkim  =&gt;   r, s
          aspf   =&gt;   r, s
          p      =&gt;   none, quarantine, reject
          sp     =&gt;   none, quarantine, reject
          pct    =&gt;   integer
          fo     =&gt;   string
      },
      record   =&gt; [
         {  row =&gt; {
               source_ip     =&gt;   # IPAddress
               count         =&gt;   # integer
               policy_evaluated =&gt; {       # min=1
                  disposition =&gt;           # none, quarantine, reject
                  dkim        =&gt;           # pass, fail
                  spf         =&gt;           # pass, fail
                  reason      =&gt; [         # min 0, max unbounded
                      {   type    =&gt;    # forwarded sampled_out, trusted_forwarder, mailing_list, local_policy, other
                          comment =&gt;    # string, min 0
                      },
                  ],
                }
            },
            identifiers =&gt; {
                envelope_to    min=0
                envelope_from  min=1
                header_from    min=1
            },
            auth_results =&gt; {
               spf =&gt; [            # min 1, max unbounded
                  {  domain  =&gt;    # min 1
                     scope   =&gt;    # min 1, helo, mfrom
                     result  =&gt;    # min 1, none neutral pass fail softfail temperror permerror
                  }
               ]                   # ( unknown -&gt; temperror, error -&gt; permerror )
               dkim   =&gt; [                # min 0, max unbounded
                  {  domain       =&gt;  ,   # min 1, the d= parameter in the signature
                     selector     =&gt;  ,   # min 0, string
                     result       =&gt;  ,   # none pass fail policy neutral temperror permerror
                     human_result =&gt;      # min 0, string
                  },
               ],
            },
        ]
     },
  };
</pre> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
