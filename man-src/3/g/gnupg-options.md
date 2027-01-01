---
title: "GnuPG::Options(3)"
name: "gnupg-options"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-options/"
description: "GnuPG::Options – GnuPG options embodiment"
---

<p>GnuPG::Options – GnuPG options embodiment</p> <h2>SYNOPSIS</h2>
<pre><code>  # assuming $gnupg is a GnuPG::Interface object
  $gnupg-&gt;options-&gt;armor( 1 );
  $gnupg-&gt;options-&gt;push_recipients( 'ftobin', '0xABCD1234ABCD1234ABCD1234ABCD1234ABCD1234' );</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::Options objects are generally not instantiated on their own, but rather as part of a GnuPG::Interface object.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members.</dd> 
<dt>hash_init( <i>%args</i><i></i> ).</dt> 
 
<dt>copy</dt> 
<dd>Returns a copy of this object. Useful for 'saving' options.</dd> 
<dt>get_args</dt> 
<dd>Returns a list of arguments to be passed to GnuPG based on data members which are 'meta_' options, regular options, and then <i>extra_args</i>, in that order.</dd>
</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>homedir</dt> 
 
<dt>armor</dt> 
 
<dt>textmode</dt> 
 
<dt>default_key</dt> 
 
<dt>no_greeting</dt> 
 
<dt>verbose</dt> 
 
<dt>no_verbose</dt> 
 
<dt>quiet</dt> 
 
<dt>batch</dt> 
 
<dt>always_trust</dt> 
 
<dt>comment</dt> 
 
<dt>status_fd</dt> 
 
<dt>logger_fd</dt> 
 
<dt>passphrase_fd</dt> 
 
<dt>compress_algo</dt> 
 
<dt>force_v3_sigs</dt> 
 
<dt>rfc1991</dt> 
 
<dt>openpgp</dt> 
 
<dt>options</dt> 
 
<dt>no_options</dt> 
 
<dt>encrypt_to</dt> 
 
<dt>recipients</dt> 

</dl>
<p>These options correlate directly to many GnuPG options. For those that are boolean to GnuPG, simply that argument is passed. For those that are associated with a scalar, that scalar is passed passed as an argument appropriate. For those that can be specified more than once, such as <b>recipients</b>, those are considered lists and passed accordingly. Each are undefined or false to begin.</p> <h3>Meta Options</h3>
<p>Meta options are those which do not correlate directly to any option in GnuPG, but rather are generally a bundle of options used to accomplish a specific goal, such as obtaining compatibility with PGP 5. The actual arguments each of these reflects may change with time. Each defaults to false unless otherwise specified.</p>
<p>These options are being designed and to provide a non-GnuPG-specific abstraction, to help create compatibility with a possible PGP::Interface module.</p>
<p>To help avoid confusion, methods with take a form of a key as an object shall be prepended with <i>_id(s)</i> if they only take an id; otherwise assume an object of type GnuPG::Key is required.</p>
<dl> 
<dt>meta_pgp_5_compatible</dt> 
<dd>If true, arguments are generated to try to be compatible with PGP 5.x.</dd> 
<dt>meta_pgp_2_compatible</dt> 
<dd>If true, arguments are generated to try to be compatible with PGP 2.x.</dd> 
<dt>meta_interactive</dt> 
<dd>If false, arguments are generated to try to help the using program use GnuPG in a non-interactive environment, such as CGI scripts. Default is true.</dd> 
<dt>meta_signing_key_id</dt> 
<dd>This scalar reflects the key used to sign messages. Currently this is synonymous with <i>default-key</i>.</dd> 
<dt>meta_signing_key</dt> 
<dd>This GnuPG::Key object reflects the key used to sign messages.</dd> 
<dt>meta_recipients_key_ids</dt> 
<dd>This list of scalar key ids are used to generate the appropriate arguments having these keys as recipients.</dd> 
<dt>meta_recipients_keys</dt> 
<dd>This list of keys of the type GnuPG::Key are used to generate the appropriate arguments having these keys as recipients. You probably want to have this list be of the inherited class GnuPG::SubKey, as in most instances, OpenPGP keypairs have the encyrption key as the subkey of the primary key, which is used for signing.</dd>
</dl> <h3>Other Data Members</h3>
<dl> 
<dt>extra_args</dt> 
<dd>This is a list of any other arguments used to pass to GnuPG. Useful to pass an argument not yet covered in this package.</dd>
</dl> <h2>SEE ALSO</h2>
<p>GnuPG::Interface,</p>
