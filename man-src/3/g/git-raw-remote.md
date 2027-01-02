---
title: "Git::Raw::Remote(3)"
name: "git-raw-remote"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-remote/"
description: "Git::Raw::Remote – Git remote class"
---

<p>Git::Raw::Remote – Git remote class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    # add a new remote
    my $remote = Git::Raw::Remote -&gt; create($repo, 'origin', $url);
    # connect the remote and set the acquire credentials callback
    $remote -&gt; connect('fetch', {
      'credentials' =&gt; sub {
        Git::Raw::Cred -&gt; userpass($usr, $pwd)
      },
    });
    # fetch from the remote and update the local tips
    $remote -&gt; download;
    $remote -&gt; update_tips({
      'update_tips' =&gt; sub {
        my ($ref, $a, $b) = @_;
        print "Updated $ref: $a -&gt; $b", "\n";
      }
    });
    # disconnect
    $remote -&gt; disconnect;
    my $empty_repo = Git::Raw::Repository -&gt; new;
    my $anonymous_remote = Git::Raw::Remote -&gt; create_anonymous($repo, $url);
    my $list = $anonymous_remote -&gt; ls;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Git::Raw::Remote&quot; represents a Git remote.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo, $name, $url, [$fetch] )</h3>
<p>Create a remote with the default fetch refspec or $fetch if provided, and add it to the repository's configuration.</p> <h3>create_anonymous( $repo, $url )</h3>
<p>Create a remote in memory (anonymous).</p> <h3>load( $repo, $name )</h3>
<p>Load an existing remote. Returns a Git::Raw::Remote object if the remote was found, otherwise &quot;undef&quot;.</p> <h3>delete( $repo, $name )</h3>
<p>Delete an existing remote.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the remote.</p> <h3>default_branch( )</h3>
<p>Retrieve the default branch of remote repository, that is, the branch which HEAD points to. If the remote does not support reporting this information directly, it performs the guess as git does, that is, if there are multiple branches which point to the same commit, the first one is chosen. If the master branch is a candidate, it wins. If the information cannot be determined, this function will return &quot;undef&quot;. <b>Note</b>, this function should only be called after the remote has established a connection.</p> <h3>name( )</h3>
<p>Retrieve the name of the remote.</p> <h3>rename( $repo, $old_name, $new_name, [ \@problems ] )</h3>
<p>Rename a remote. Non-default refspecs cannot be renamed and will be stored in @problems if provided.</p> <h3>url( [ $url ] )</h3>
<p>Retrieve the URL of the remote. If $url is passed, the remote's URL will be updated and returned.</p> <h3>pushurl( [ $url ] )</h3>
<p>Retrieve the push URL for the remote. If $url is passed, the remote's push URL will be updated and returned.</p> <h3>add_fetch( $spec )</h3>
<p>Add a fetch spec to the remote.</p> <h3>add_push( $spec )</h3>
<p>Add a push spec to the remote.</p> <h3>refspec_count( )</h3>
<p>Retrieve the refspec count.</p> <h3>refspecs( )</h3>
<p>Retrieve the remote's refspecs. Returns a list of Git::Raw::RefSpec objects.</p> <h3>ls( )</h3>
<p>Retrieve the list of refs at the remote. Returns a hash reference where the key is the name of the reference, and the value is a hash reference containing the following values:</p>
<ul> <li>&quot;local&quot; <p>Whether the reference exists locally.</p> </li> <li>&quot;id&quot; <p>The OID of the reference.</p> </li> <li>&quot;lid&quot; <p>The local OID of the reference (optional).</p> </li>
</ul> <h3>fetch( [ \%fetch_opts, [ \@refspecs ] ] )</h3>
<p>Download new data and update tips. Convenience function to connect to a remote, download the data, disconnect and update the remote-tracking branches. @refspecs is an optional list of refspecs to use for the negotiation with the server to determine the missing objects that need to be downloaded. Valid fields for the %fetch_opts hash are:</p>
<ul> <li>&quot;callbacks&quot; <p>See &quot;CALLBACKS&quot; in CALLBACKS.</p> </li> <li>&quot;prune&quot; <p>NOT IMPLEMENTED.</p> </li> <li>&quot;update_fetchead&quot; <p>NOT IMPLEMENTED.</p> </li> <li>&quot;download_tags&quot; <p>NOT IMPLEMENTED.</p> </li> <li>&quot;custom_headers&quot; <p>NOT IMPLEMENTED.</p> </li>
</ul> <h3>push( \@refspecs, [ \%push_opts ] )</h3>
<p>Perform all the steps of a push, including uploading new data and updating the remote tracking-branches. Valid fields for the %push_opts hash are:</p>
<ul> <li>&quot;callbacks&quot; <p>See &quot;CALLBACKS&quot; in CALLBACKS.</p> </li> <li>&quot;custom_headers&quot; <p>NOT IMPLEMENTED.</p> </li>
</ul> <h3>connect( $direction, [ \%callbacks ] )</h3>
<p>Connect to the remote. The $direction should either be &quot;fetch&quot; or &quot;push&quot;.</p> <h3>disconnect( )</h3>
<p>Disconnect the remote.</p> <h3>download( [ \%fetch_opts, [ \@refspecs ] ] )</h3>
<p>Download the remote packfile. See &quot;Git::Raw::Remote-&gt;fetch()&quot; for valid %fetch_opts and @refspecs values.</p> <h3>upload( \@refspecs, [ \%push_opts ] )</h3>
<p>Create a packfile and send it to the server. @refspecs is a list of refspecs to use for the negotiation with the server to determine the missing objects that need to be uploaded.</p> <h3>prune( [ \%callbacks ] )</h3>
<p>Prune tracking refs that are no longer present on remote.</p> <h3>update_tips( [ \%callbacks ] )</h3>
<p>Update the tips to the new status.</p> <h3>is_connected( )</h3>
<p>Check if the remote is connected.</p> <h2>CALLBACKS</h2> <h3>credentials</h3>
<p>The callback to be called any time authentication is required to connect to the remote repository. The callback receives a string $url containing the URL of the remote, the $user extracted from the URL and a list of supported authentication $types. The callback should return either a Git::Raw::Cred object or alternatively &quot;undef&quot; to abort the authentication process. $types may contain one or more of the following:</p>
<ul> <li>&quot;userpass_plaintext&quot; <p>Plaintext username and password.</p> </li> <li>&quot;ssh_key&quot; <p>A SSH key from disk</p> </li> <li>&quot;ssh_custom&quot; <p>A SSH key with a custom signature function.</p> </li> <li>&quot;ssh_interactive&quot; <p>Keyboard-interactive based SSH authentication</p> </li> <li>&quot;username&quot; <p>Username-only credential information.</p> </li> <li>&quot;default&quot; <p>A key for NTLM/Kerberos default credentials.</p> </li>
</ul>
<p><b>Note:</b> this callback may be invoked more than once.</p> <h3>certificate_check</h3>
<p>Callback to be invoked if cert verification fails. The callback receives a Git::Raw::Cert::X509 or Git::Raw::Cert::HostKey object, a truthy value $valid and $host. This callback should return a negative number to abort.</p> <h3>sideband_progress</h3>
<p>Textual progress from the remote. Text sent over the progress side-band will be passed to this function (this is the 'counting objects' output or any other information the remote sends). The callback receives a string $msg containing the progress information.</p> <h3>transfer_progress</h3>
<p>During the download of new data, this will be regularly called with the current count of progress done by the indexer. The callback receives a Git::Raw::TransferProgress object.</p> <h3>update_tips</h3>
<p>Each time a reference is updated locally, this function will be called with information about it. The callback receives a string containing the reference $ref of the reference that was updated, and the two OID's $a before and after $b the update. $a will be &quot;undef&quot; if the reference was created, likewise $b will be &quot;undef&quot; if the reference was removed.</p> <h3>push_transfer_progress</h3>
<p>During the upload of new data, this will regularly be called with the transfer progress. The callback receives the following integers: $current, $total and $bytes.</p> <h3>push_update_reference</h3>
<p>For each of the updated references, this will be called with a status report for the reference. The callback receives $ref and $msg as strings. If $msg is defined, the reference mentioned in $ref has not been updated.</p> <h3>push_negotation</h3>
<p>The callbacks receives a list of updates that will be sent to the destination. Each items consists of $src_refname, $dst_refname as well as their OIDs, $src and $dst. This callback should return a negative number to abort.</p> <h3>pack_progress</h3>
<p>During the packing of new data, this will regularly be called with the progress of the pack operation. Be aware that this is called inline with pack building operations, so performance may be affected. The callback receives the following integers: $stage, $current and $total.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
