---
title: "Debbugs::Recipients(3)"
name: "debbugs-recipients"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-recipients/"
description: "Debbugs::Recipients – Determine recipients of messages from the bts"
---

<p>Debbugs::Recipients -- Determine recipients of messages from the bts</p>   <h2>BUGS</h2>
<p>None known.</p> <h3>add_recipients</h3>
<pre>     add_recipients(data =&gt; $data,
                    recipients =&gt; \%recipients;
                   );
</pre>
<p>Given data (from read_bug or similar) (or an arrayref of data), calculates the addresses which need to receive mail involving this bug.</p>
<dl> 
<dt>data -- Data from read_bug or similar; can be an arrayref of data</dt> 
 
<dt>recipients -- hashref of recipient data structure; pass to subsequent calls of add_recipients or</dt> 
 
<dt>debug -- optional</dt> 

</dl> <h3>determine_recipients</h3>
<pre>     my @recipients = determine_recipients(recipients =&gt; \%recipients,
                                           bcc =&gt; 1,
                                          );
     my %recipients =&gt; determine_recipients(recipients =&gt; \%recipients,);
     # or a crazy example:
     send_mail_message(message =&gt; $message,
                       recipients =&gt;
                        [make_list(
                          values %{{determine_recipients(
                                recipients =&gt; \%recipients)
                                  }})
                        ],
                      );
</pre>
<p>Using the recipient hashref, determines the set of recipients.</p>
<p>If you specify one of &quot;bcc&quot;, &quot;cc&quot;, or &quot;to&quot;, you will receive only a LIST of recipients which the main should be Bcc'ed, Cc'ed, or To'ed respectively. By default, a LIST with keys bcc, cc, and to is returned with ARRAYREF values corresponding to the users to whom a message should be sent.</p>
<dl> 
<dt>address_only -- whether to only return mail addresses without reasons or realnamesq</dt> 

</dl>
<p>Passing more than one of bcc, cc or to is a fatal error.</p> <h2>PRIVATE FUNCTIONS</h2> <h3>_add_address</h3>
<pre>          _add_address(recipients =&gt; $param{recipients},
                       address =&gt; $addmaint,
                       reason =&gt; $param{data}{package},
                       bug_num =&gt; $param{data}{bug_num},
                       type  =&gt; 'cc',
                      );
</pre>
