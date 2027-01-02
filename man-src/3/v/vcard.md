---
title: "vCard(3)"
name: "vcard"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vcard/"
description: "vCard – Read, write, and edit vCards"
---

<p>vCard – Read, write, and edit vCards</p> <h2>SYNOPSIS</h2>
<pre><code>    use vCard;
    # create the object
    my $vcard = vCard-&gt;new;
    # these methods load vCard data
    # (see method documentation for details)
    $vcard-&gt;load_file($filename); 
    $vcard-&gt;load_string($string); 
    $vcard-&gt;load_hashref($hashref); 
    # simple getters/setters
    $vcard-&gt;full_name('Bruce Banner, PhD');
    $vcard-&gt;title('Research Scientist');
    $vcard-&gt;photo('http://example.com/bbanner.gif');
    # complex getters/setters
    $vcard-&gt;phones([
        { type =&gt; ['work', 'text'], number =&gt; '651-290-1234', preferred =&gt; 1 },
        { type =&gt; ['home'],         number =&gt; '651-290-1111' }
    ]);
    $vcard-&gt;email_addresses([
        { type =&gt; ['work'], address =&gt; 'bbanner@ssh.secret.army.mil' },
        { type =&gt; ['home'], address =&gt; 'bbanner@timewarner.com'      },
    ]);
    # these methods output data in vCard format
    my $file   = $vcard-&gt;as_file($filename); # writes to $filename
    my $string = $vcard-&gt;as_string;          # returns a string</code></pre><h2>DESCRIPTION</h2>
<p>A vCard is a digital business card. vCard and vCard::AddressBook provide an API for parsing, editing, and creating vCards.</p>
<p>This module is built on top of Text::vCard. It provides a more intuitive user interface.</p>
<p>To handle an address book with several vCard entries in it, start with vCard::AddressBook and then come back to this module.</p>
<p>Note that the vCard RFC requires <b>version()</b> and <b>full_name()</b>. This module does not check or warn if these conditions have not been met.</p> <h2>ENCODING AND UTF-8</h2>
<p>See the 'ENCODING AND UTF-8' section of vCard::AddressBook.</p> <h2>METHODS</h2> <h3>load_hashref($hashref)</h3>
<p>$hashref should look like this:</p>

<pre>    full_name    =&gt; 'Bruce Banner, PhD',
    given_names  =&gt; ['Bruce'],
    family_names =&gt; ['Banner'],
    title        =&gt; 'Research Scientist',
    photo        =&gt; 'http://example.com/bbanner.gif',
    phones       =&gt; [
        { type =&gt; ['work'], number =&gt; '651-290-1234', preferred =&gt; 1 },
        { type =&gt; ['cell'], number =&gt; '651-290-1111' },
    },
    addresses =&gt; [
        { type =&gt; ['work'], ... },
        { type =&gt; ['home'], ... },
    ],
    email_addresses =&gt; [
        { type =&gt; ['work'], address =&gt; 'bbanner@shh.secret.army.mil' },
        { type =&gt; ['home'], address =&gt; 'bbanner@timewarner.com' },
    ],
</pre>
<p>Returns $self in case you feel like chaining.</p> <h3>load_file($filename)</h3>
<p>Returns $self in case you feel like chaining.</p> <h3>load_string($string)</h3>
<p>Returns $self in case you feel like chaining. This method assumes $string is decoded (but not MIME decoded).</p> <h3><b>as_string()</b></h3>
<p>Returns the vCard as a string.</p> <h3>as_file($filename)</h3>
<p>Write data in vCard format to $filename.</p>
<p>Dies if not successful.</p> <h2>SIMPLE GETTERS/SETTERS</h2>
<p>These methods accept and return strings.</p> <h3><b>version()</b></h3>
<p>Version number of the vcard. Defaults to '4.0'</p> <h3><b>full_name()</b></h3>
<p>A person's entire name as they would like to see it displayed.</p> <h3><b>title()</b></h3>
<p>A person's position or job.</p> <h3><b>photo()</b></h3>
<p>This should be a link. Accepts a string or a URI object. This method always returns a URI object.</p>
<p>TODO: handle binary images using the data uri schema</p> <h3><b>birthday()</b></h3> <h3><b>timezone()</b></h3> <h2>COMPLEX GETTERS/SETTERS</h2>
<p>These methods accept and return array references rather than simple strings.</p> <h3><b>family_names()</b></h3>
<p>Accepts/returns an arrayref of family names (aka surnames).</p> <h3><b>given_names()</b></h3>
<p>Accepts/returns an arrayref.</p> <h3><b>other_names()</b></h3>
<p>Accepts/returns an arrayref of names which don't qualify as family_names or given_names.</p> <h3><b>honorific_prefixes()</b></h3>
<p>Accepts/returns an arrayref. eg &quot;[ 'Dr.' ]&quot;</p> <h3><b>honorific_suffixes()</b></h3>
<p>Accepts/returns an arrayref. eg &quot;[ 'Jr.', 'MD' ]&quot;</p> <h3><b>phones()</b></h3>
<p>Accepts/returns an arrayref that looks like:</p>

<pre>  [
    { type =&gt; ['work'], number =&gt; '651-290-1234', preferred =&gt; 1 },
    { type =&gt; ['cell'], number =&gt; '651-290-1111' },
  ]
</pre> <h3><b>addresses()</b></h3>
<p>Accepts/returns an arrayref that looks like:</p>

<pre>  [
    { type =&gt; ['work'], street =&gt; 'Main St', preferred =&gt; 0 },
    { type      =&gt; ['home'], 
      pobox     =&gt; 1234,
      extended  =&gt; 'asdf',
      street    =&gt; 'Army St',
      city      =&gt; 'Desert Base',
      region    =&gt; '',
      post_code =&gt; '',
      country   =&gt; 'USA',
      preferred =&gt; 1,
    },
  ]
</pre> <h3><b>email_addresses()</b></h3>
<p>Accepts/returns an arrayref that looks like:</p>

<pre>  [
    { type =&gt; ['work'], address =&gt; 'bbanner@ssh.secret.army.mil' },
    { type =&gt; ['home'], address =&gt; 'bbanner@timewarner.com', preferred =&gt; 1 },
  ]
</pre> <h2>AUTHOR</h2>
<p>Eric Johnson (kablamo), github ~!at!~ iijo dot org</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Foxtons &lt;http://foxtons.co.uk&gt; for making this module possible by donating a significant amount of developer time.</p>
