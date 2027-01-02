---
title: "Email::Find(3)"
name: "email-find"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-find/"
description: "Email::Find – Find RFC 822 email addresses in plain text"
---

<p>Email::Find – Find RFC 822 email addresses in plain text</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Find;
  # new object oriented interface
  my $finder = Email::Find-&gt;new(\&amp;callback);
  my $num_found - $finder-&gt;find(\$text);
  # good old functional style
  $num_found = find_emails($text, \&amp;callback);</code></pre><h2>DESCRIPTION</h2>
<p>Email::Find is a module for finding a <i>subset</i> of RFC 822 email addresses in arbitrary text (see &quot;CAVEATS&quot;). The addresses it finds are not guaranteed to exist or even actually be email addresses at all (see &quot;CAVEATS&quot;), but they will be valid RFC 822 syntax.</p>
<p>Email::Find will perform some heuristics to avoid some of the more obvious red herrings and false addresses, but there's only so much which can be done without a human.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $finder = Email::Find-&gt;new(\&amp;callback);
    </pre> <p>Constructs new Email::Find object. Specified callback will be called with each email as they're found.</p> </dd> 
<dt>find</dt> 
<dd> <pre>  $num_emails_found = $finder-&gt;find(\$text);
    </pre> <p>Finds email addresses in the text and executes callback registered.</p> <p>The callback is given two arguments. The first is a Mail::Address object representing the address found. The second is the actual original email as found in the text. Whatever the callback returns will replace the original text.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>For backward compatibility, Email::Find exports one function, <b>find_emails()</b>. It works very similar to URI::Find's <b>find_uris()</b>.</p> <h2>EXAMPLES</h2>
<pre>  use Email::Find;
  # Simply print out all the addresses found leaving the text undisturbed.
  my $finder = Email::Find-&gt;new(sub {
                                    my($email, $orig_email) = @_;
                                    print &quot;Found &quot;.$email-&gt;format.&quot;\n&quot;;
                                    return $orig_email;
                                });
  $finder-&gt;find(\$text);
  # For each email found, ping its host to see if its alive.
  require Net::Ping;
  $ping = Net::Ping-&gt;new;
  my %Pinged = ();
  my $finder = Email::Find-&gt;new(sub {
                                    my($email, $orig_email) = @_;
                                    my $host = $email-&gt;host;
                                    next if exists $Pinged{$host};
                                    $Pinged{$host} = $ping-&gt;ping($host);
                                });
  $finder-&gt;find(\$text);
  while( my($host, $up) = each %Pinged ) {
      print &quot;$host is &quot;. $up ? 'up' : 'down' .&quot;\n&quot;;
  }
  # Count how many addresses are found.
  my $finder = Email::Find-&gt;new(sub { $_[1] });
  print &quot;Found &quot;, $finder-&gt;find(\$text), &quot; addresses\n&quot;;
  # Wrap each address in an HTML mailto link.
  my $finder = Email::Find-&gt;new(
      sub {
          my($email, $orig_email) = @_;
          my($address) = $email-&gt;format;
          return qq|&lt;a href=&quot;mailto:$address&quot;&gt;$orig_email&lt;/a&gt;|;
      },
  );
  $finder-&gt;find(\$text);
</pre> <h2>SUBCLASSING</h2>
<p>If you want to change the way this module works in finding email address, you can do it by making your subclass of Email::Find, which overrides &quot;addr_regex&quot; and &quot;do_validate&quot; method.</p>
<p>For example, the following class can additionally find email addresses with dot before at mark. This is illegal in RFC822, see Email::Valid::Loose for details.</p>

<pre>  package Email::Find::Loose;
  use base qw(Email::Find);
  use Email::Valid::Loose;
  # should return regex, which Email::Find will use in finding
  # strings which are &quot;thought to be&quot; email addresses
  sub addr_regex {
      return $Email::Valid::Loose::Addr_spec_re;
  }
  # should validate $addr is a valid email or not.
  # if so, return the address as a string.
  # else, return undef
  sub do_validate {
      my($self, $addr) = @_;
      return Email::Valid::Loose-&gt;address($addr);
  }
</pre>
<p>Let's see another example, which validates if the address is an existent one or not, with Mail::CheckUser module.</p>

<pre>  package Email::Find::Existent;
  use base qw(Email::Find);
  use Mail::CheckUser qw(check_email);
  sub do_validate {
      my($self, $addr) = @_;
      return check_email($addr) ? $addr : undef;
  }
</pre> <h2>CAVEATS</h2>
<dl> 
<dt>Why a subset of RFC 822?</dt> 
<dd>I say that this module finds a <i>subset</i> of RFC 822 because if I attempted to look for <i>all</i> possible valid RFC 822 addresses I'd wind up practically matching the entire block of text! The complete specification is so wide open that its difficult to construct soemthing that's <i>not</i> an RFC 822 address. <p>To keep myself sane, I look for the 'address spec' or 'global address' part of an RFC 822 address. This is the part which most people consider to be an email address (the 'foo@bar.com' part) and it is also the part which contains the information necessary for delivery.</p> </dd> 
<dt>Why are some of the matches not email addresses?</dt> 
<dd>Alas, many things which aren't email addresses <i>look</i> like email addresses and parse just fine as them. The biggest headache is email and usenet and email message IDs. I do my best to avoid them, but there's only so much cleverness you can pack into one library.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2000, 2001 Michael G Schwern &lt;schwern@pobox.com&gt;. All rights reserved.</p>
<p>Current maintainer is Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;.</p> <h2>THANKS</h2>
<p>Schwern thanks to Jeremy Howard for his patch to make it work under 5.005.</p> <h2>LICENSE</h2>
<p>This module is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The author <b>STRONGLY SUGGESTS</b> that this module not be used for the purposes of sending unsolicited email (ie. spamming) in any way, shape or form or for the purposes of generating lists for commercial sale.</p>
<p>If you use this module for spamming I reserve the right to make fun of you.</p> <h2>SEE ALSO</h2>
<p>Email::Valid, RFC 822, URI::Find, Apache::AntiSpam, Email::Valid::Loose</p>
