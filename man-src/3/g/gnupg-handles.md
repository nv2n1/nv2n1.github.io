---
title: "GnuPG::Handles(3)"
name: "gnupg-handles"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-handles/"
description: "GnuPG::Handles – GnuPG handles bundle"
---

<p>GnuPG::Handles – GnuPG handles bundle</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Handle;
  my ( $stdin, $stdout, $stderr,
       $status_fh, $logger_fh, $passphrase_fh,
     )
    = ( IO::Handle-&gt;new(), IO::Handle-&gt;new(), IO::Handle-&gt;new(),
        IO::Handle-&gt;new(), IO::Handle-&gt;new(), IO::Handle-&gt;new(),
      );
  my $handles = GnuPG::Handles-&gt;new
    ( stdin      =&gt; $stdin,
      stdout     =&gt; $stdout,
      stderr     =&gt; $stderr,
      status     =&gt; $status_fh,
      logger     =&gt; $logger_fh,
      passphrase =&gt; $passphrase_fh,
    );</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::Handles objects are generally instantiated to be used in conjunction with methods of objects of the class GnuPG::Interface. GnuPG::Handles objects represent a collection of handles that are used to communicate with GnuPG.</p> <h2>OBJECT METHODS</h2> <h3>Initialization Methods</h3>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members.</dd> 
<dt>hash_init( <i>%args</i><i></i> ).</dt> 

</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>stdin</dt> 
<dd>This handle is connected to the standard input of a GnuPG process.</dd> 
<dt>stdout</dt> 
<dd>This handle is connected to the standard output of a GnuPG process.</dd> 
<dt>stderr</dt> 
<dd>This handle is connected to the standard error of a GnuPG process.</dd> 
<dt>status</dt> 
<dd>This handle is connected to the status output handle of a GnuPG process.</dd> 
<dt>logger</dt> 
<dd>This handle is connected to the logger output handle of a GnuPG process.</dd> 
<dt>passphrase</dt> 
<dd>This handle is connected to the passphrase input handle of a GnuPG process.</dd> 
<dt>command</dt> 
<dd>This handle is connected to the command input handle of a GnuPG process.</dd> 
<dt>options</dt> 
<dd>This is a hash of hashrefs of settings pertaining to the handles in this object. The outer-level hash is keyed by the names of the handle the setting is for, while the inner is keyed by the setting being referenced. For example, to set the setting &quot;direct&quot; to true for the filehandle &quot;stdin&quot;, the following code will do:  <pre>    # assuming $handles is an already-created
    # GnuPG::Handles object, this sets all
    # options for the filehandle stdin in one blow,
    # clearing out all others
    $handles-&gt;options( 'stdin', { direct =&gt; 1 } );
    # this is useful to just make one change
    # to the set of options for a handle
    $handles-&gt;options( 'stdin' )-&gt;{direct} = 1;
    # and to get the setting...
    $setting = $handles-&gt;options( 'stdin' )-&gt;{direct};
    # and to clear the settings for stdin
    $handles-&gt;options( 'stdin', {} );
    </pre> <p>The currently-used settings are as follows:</p> </dd>
</dl> <dl> 
<dt>direct</dt> 
<dd>If the setting &quot;direct&quot; is true for a handle, the GnuPG process spawned will access the handle directly. This is useful for having the GnuPG process read or write directly to or from an already-opened file.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>GnuPG::Interface,</p>
