---
title: "App::Parcimonie(3)"
name: "app-parcimonie"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-parcimonie/"
description: "App::Parcimonie – tools for the parcimonie program"
---

<p>App::Parcimonie – tools for the parcimonie program</p> <h2>SYNOPSIS</h2>
<pre><code>See bin/parcimonie :)</code></pre> <h2>SUBROUTINES</h2> <h3>pickRandomItems(N, @list)</h3>
<p>Returns a list of N unique items picked at random from the input list.</p> <h3><b>gpg_is_v21()</b></h3>
<p>Detects the version of the gpg binary in the $PATH. Returns true iff. it is 2.1 or newer.</p> <h3><b>gpgPublicKeys()</b></h3>
<p>Returns the list of key fingerprints found in the public keyring.</p>
<p>Args: <br/> - $gnupg_options: reference to a hash passed to -&gt;hash_init</p> <h3>gpgRecvKeys( $keyids, $gnupg_options )</h3>
<p>Imports the keys with the given key IDs from a keyserver.</p>
<p>Args: <br/> - $keyids: reference to an array of key IDs <br/> - $gnupg_options: reference to a hash passed to -&gt;hash_init</p> <h3>checkGpgHasDefinedKeyserver</h3>
<p>Throws an exception if no keyserver is defined in GnuPG configuration.</p>
<p>When using GnuPG 2.x, a keyserver can be defined either in dirmngr's configuration or in good old gpg.conf, so we check both.</p> <h3>averageLapseTime</h3>
<p>Argument: number of public keys in the keyring. Returns the desirable average lapse time (in seconds) between two key fetches.</p>
