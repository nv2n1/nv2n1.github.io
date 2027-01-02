---
title: "nix3-help-stores(1)"
name: "nix3-help-stores"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-help-stores/"
description: "nix help-stores – show help about store types and their settings"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix help-stores - show help about store types and their settings</p> <h2>Synopsis</h2>
<p>nix help-stores [option…]</p><p>Nix supports different types of stores:</p><ul> <li><b>Dummy Store</b>  </li> <li><b>Experimental Local Overlay Store</b>  </li> <li><b>Experimental SSH Store</b>  </li> <li><b>Experimental SSH Store with filesystem mounted</b>  </li> <li><b>HTTP Binary Cache Store</b>  </li> <li><b>Local Binary Cache Store</b>  </li> <li><b>Local Daemon Store</b>  </li> <li><b>Local Store</b>  </li> <li><b>S3 Binary Cache Store</b>  </li> <li><b>SSH Store</b></li>
</ul><h3>Store URL format</h3><p>Stores are specified using a URL-like syntax. For example, the command</p><pre><code># nix path-info --store https://cache.nixos.org/ --json \
  /nix/store/1542dip9i7k4f24y6hqgd04hmvid9hr5-coreutils-9.1</code></pre><p>fetches information about a store path in the HTTP binary cache located at https://cache.nixos.org/, which is a type of store.</p><p>Store URLs can specify store settings using URL query strings, i.e. by appending ?name1=value1&amp;name2=value2&amp;... to the URL. For instance,</p><pre><code>--store ssh://machine.example.org?ssh-key=/path/to/my/key</code></pre><p>tells Nix to access the store on a remote machine via the SSH protocol, using /path/to/my/key as the SSH private key. The supported settings for each store type are documented below.</p><p>The special store URL auto causes Nix to automatically select a store as follows:</p><ul> <li>Use the <b>local store</b> /nix/store if /nix/var/nix is writable by the current user.</li> <li>Otherwise, if /nix/var/nix/daemon-socket/socket exists, <b>connect</b> <b>to the Nix daemon listening on that socket</b>.</li> <li>Otherwise, on Linux only, use the <b>local chroot store</b> ~/.local/share/nix/root, which will be created automatically if it does not exist.</li> <li>Otherwise, use the <b>local store</b> /nix/store.</li>
</ul><h2>Dummy Store</h2>
<p><b>Store URL format</b>: dummy://</p>
<p>This store type represents a store in memory. Store objects can be read and written, but only so long as the store is open. Once the store is closed, all data will be discarded.</p>
<p>It’s useful when you want to use the Nix evaluator when no actual Nix store exists, e.g.</p>

<pre># nix eval --store dummy:// --expr '1 + 2'
</pre> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>read-only</dd>
<dd>Make any sort of write fail instead of succeeding. No additional memory will be used, because no information needs to be stored.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Experimental Local Overlay Store</h2> <p><b>Warning</b></p>
<p>This store is part of an <b>experimental feature</b>.</p>
<p>To use this store, make sure the <b></b>local-overlay-store experimental feature is enabled. For example, include the following in <b></b>nix.conf:</p>

<pre>extra-experimental-features = local-overlay-store
</pre> <p><b>Store URL format</b>: local-overlay</p>
<p>This store type is a variation of the [local store] designed to leverage Linux’s <b>Overlay Filesystem</b> (OverlayFS for short). Just as OverlayFS combines a lower and upper filesystem by treating the upper one as a patch against the lower, the local overlay store combines a lower store with an upper almost-[local store]. (“almost” because while the upper filesystems for OverlayFS is valid on its own, the upper almost-store is not a valid local store on its own because some references will dangle.) To use this store, you will first need to configure an OverlayFS mountpoint <b>appropriately</b> as Nix will not do this for you (though it will verify the mountpoint is configured correctly).</p> <h3>Conceptual parts of a local overlay store</h3>
<p><i>This is a more abstract/conceptual description of the parts of a layered store, an authoritative reference.</i> <i>For more “practical” instructions, see the worked-out example in the next subsection.</i></p>
<p>The parts of a local overlay store are as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>Lower store</b>:</dd>
<dd>Specified with the <b></b>lower-store setting.</dd><dd>This is any store implementation that includes a store directory as part of the native operating system filesystem. For example, this could be a [local store], [local daemon store], or even another local overlay store.</dd> 
 
<dd>The local overlay store never tries to modify the lower store in any way. Something else could modify the lower store, but there are restrictions on this Nix itself requires that this store only grow, and not change in other ways. For example, new store objects can be added, but deleting or modifying store objects is not allowed in general, because that will confuse and corrupt any local overlay store using those objects. (In addition, the underlying filesystem overlay mechanism may impose additional restrictions, see below.)</dd> 
 
<dd>The lower store must not change while it is mounted as part of an overlay store. To ensure it does not, you might want to mount the store directory read-only (which then requires the [read-only] parameter to be set to true).</dd></dl> <dl> 
<dt>•</dt> 
<dd><b>Lower store directory</b>:</dd>
<dd>Specified with lower-store.real setting.</dd><dd>This is the directory used/exposed by the lower store.</dd> 
 
<dd>As specified above, Nix requires the local store can only grow not change in other ways. Linux’s OverlayFS in addition imposes the further requirement that this directory cannot change at all. That means that, while any local overlay store exists that is using this store as a lower store, this directory must not change.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b>Lower metadata source</b>:</dd>
<dd>Not directly specified. A consequence of the lower-store setting, depending on the type of lower store chosen.</dd><dd>This is abstract, just some way to read the metadata of lower store <b>store objects</b>. For example it could be a SQLite database (for the [local store]), or a socket connection (for the [local daemon store]).</dd> 
 
<dd>This need not be writable. As stated above a local overlay store never tries to modify its lower store. The lower store’s metadata is considered part of the lower store, just as the store’s <b>file system objects</b> that appear in the store directory are.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>Upper almost-store</b>:</dd>
<dd>Not directly specified. Instead the constituent parts are independently specified as described below.</dd><dd>This is almost but not quite just a [local store]. That is because taken in isolation, not as part of a local overlay store, by itself, it would appear corrupted. But combined with everything else as part of an overlay local store, it is valid.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b>Upper layer directory</b>:</dd>
<dd>Specified with <b></b>upper-layer setting.</dd><dd>This contains additional <b>store objects</b> (or, strictly speaking, their <b>file system objects</b> that the local overlay store will extend the lower store with).</dd></dl> <dl> 
<dt>•</dt> 
<dd><b>Upper store directory</b>:</dd>
<dd>Specified with the <b></b>real setting. This the same as the base local store setting, and can also be indirectly specified with the <b></b>root setting.</dd><dd>This contains all the store objects from each of the two directories.</dd> 
 
<dd>The lower store directory and upper layer directory are combined via OverlayFS to create this directory. Nix doesn’t do this itself, because it typically wouldn’t have the permissions to do so, so it is the responsibility of the user to set this up first. Nix can, however, optionally check that the OverlayFS mount settings appear as expected, matching Nix’s own settings.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b>Upper SQLite database</b>:</dd>
<dd>Not directly specified. The location of the database instead depends on the <b></b>state setting. It is always ${state}/db.</dd><dd>This contains the metadata of all of the upper layer <b>store objects</b> (everything beyond their file system objects), and also duplicate copies of some lower layer store object’s metadata. The duplication is so the metadata for the <b>closure</b> of upper layer <b>store objects</b> can be found entirely within the upper layer. (This allows us to use the same SQL Schema as the [local store]’s SQLite database, as foreign keys in that schema enforce closure metadata to be self-contained in this way.)</dd></dl> <h3>Example filesystem layout</h3>
<p>Here is a worked out example of usage, following the concepts in the previous section.</p>
<p>Say we have the following paths:</p>
<ul> <li>/mnt/example/merged-store/nix/store</li> <li>/mnt/example/store-a/nix/store</li> <li>/mnt/example/store-b</li>
</ul>
<p>Then the following store URI can be used to access a local-overlay store at /mnt/example/merged-store:</p>

<pre>local-overlay://?root=/mnt/example/merged-store&amp;lower-store=/mnt/example/store-a&amp;upper-layer=/mnt/example/store-b
</pre>
<p>The lower store directory is located at /mnt/example/store-a/nix/store, while the upper layer is at /mnt/example/store-b.</p>
<p>Before accessing the overlay store you will need to ensure the OverlayFS mount is set up correctly:</p>

<pre>mount -t overlay overlay \
  -o lowerdir=&quot;/mnt/example/store-a/nix/store&quot; \
  -o upperdir=&quot;/mnt/example/store-b&quot; \
  -o workdir=&quot;/mnt/example/workdir&quot; \
  &quot;/mnt/example/merged-store/nix/store&quot;
</pre>
<p>Note that OverlayFS requires /mnt/example/workdir to be on the same volume as the upperdir.</p>
<p>By default, Nix will check that the mountpoint as been set up correctly and fail with an error if it has not. You can override this behaviour by passing <b></b>check-mount=false if you need to.</p> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>build-dir</dd>
<dd>The directory on the host, in which derivations’ temporary build directories are created.</dd> 
 
<dd>If not set, Nix will use the builds subdirectory of its configured state directory.</dd> 
 
<dd>Note that builds are often performed by the Nix daemon, so its build-dir applies.</dd> 
 
<dd>Nix will create this directory automatically with suitable permissions if it does not exist. Otherwise its permissions must allow all users to traverse the directory (i.e. it must have o+x set, in unix parlance) for non-sandboxed builds to work correctly.</dd> 
 
<dd>This is also the location where <b></b>--keep-failed leaves its files.</dd> 
 
<dd>If Nix runs without sandbox, or if the platform does not support sandboxing with bind mounts (e.g. macOS), then the <b></b>builder’s environment will contain this directory, instead of the virtual location <b></b>sandbox-build-dir.</dd><dd><b>Warning</b></dd> 
 
<dd>build-dir must not be set to a world-writable directory. Placing temporary build directories in a world-writable place allows other users to access or modify build data that is currently in use. This alone is merely an impurity, but combined with another factor this has allowed malicious derivations to escape the build sandbox.</dd>
<dd>See also the global <b></b>build-dir setting.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>check-mount</dd>
<dd>Check that the overlay filesystem is correctly mounted.</dd> 
 
<dd>Nix does not manage the overlayfs mount point itself, but the correct functioning of the overlay store does depend on this mount point being set up correctly. Rather than just assume this is the case, check that the lowerdir and upperdir options are what we expect them to be. This check is on by default, but can be disabled if needed.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ignore-gc-delete-failure</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>local-overlay-store experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = local-overlay-store
ignore-gc-delete-failure = ...
</pre> <dl> 
 
<dd>Whether to ignore failures when deleting items with the garbage collector.</dd> 
 
<dd>Normally the garbage collector will fail with an error if the nix daemon cannot delete a file, with this setting such errors will only be printed as warnings.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log</dd>
<dd>directory where Nix stores log files.</dd> 
 
<dd><b>Default:</b> /nix/var/log/nix</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>lower-store</dd>
<dd><b>Store URL</b> for the lower store. The default is auto (i.e. use the Nix daemon or /nix/store directly).</dd> 
 
<dd>Must be a store with a store dir on the file system. Must be used as OverlayFS lower layer for this store’s store dir.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>read-only</dd>
<dd>Allow this store to be opened when its <b>database</b> is on a read-only filesystem.</dd> 
 
<dd>Normally Nix attempts to open the store database in read-write mode, even for querying (when write access is not needed), causing it to fail if the database is on a read-only filesystem.</dd> 
 
<dd>Enable read-only mode to disable locking and open the SQLite database with the <b></b>immutable parameter set.</dd><dd><b>Warning</b> Do not use this unless the filesystem is read-only.</dd> 
 
<dd>Using it when the filesystem is writable can cause incorrect query results or corruption errors if the database is changed by another process. While the filesystem the database resides on might appear to be read-only, consider whether another user or system might have write access to it.</dd>
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>real</dd>
<dd>Physical path of the Nix store.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remount-hook</dd>
<dd>Script or other executable to run when overlay filesystem needs remounting.</dd> 
 
<dd>This is occasionally necessary when deleting a store path that exists in both upper and lower layers. In such a situation, bypassing OverlayFS and deleting the path in the upper layer directly is the only way to perform the deletion without creating a “whiteout”. However this causes the OverlayFS kernel data structures to get out-of-sync, and can lead to ‘stale file handle’ errors; remounting solves the problem.</dd> 
 
<dd>The store directory is passed as an argument to the invoked executable.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>require-sigs</dd>
<dd>Whether store paths copied into this store should have a trusted signature.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>root</dd>
<dd>Directory prefixed to all other paths.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>state</dd>
<dd>Directory where Nix stores state.</dd> 
 
<dd><b>Default:</b> /dummy</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>upper-layer</dd>
<dd>Directory containing the OverlayFS upper layer for this store’s store dir.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-roots-daemon</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>local-overlay-store experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = local-overlay-store
use-roots-daemon = ...
</pre> <dl> 
 
<dd>Whether to request garbage collector roots from an external daemon.</dd> 
 
<dd>When enabled, the garbage collector connects to a Unix domain socket at <b></b>&lt;state-dir&gt;/gc-roots-socket/socket to discover additional roots that should not be collected. This is useful when the Nix daemon runs without root privileges and cannot scan /proc for runtime roots.</dd> 
 
<dd>The daemon can be started with <b></b>nix store roots-daemon.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Experimental SSH Store with filesystem mounted</h2> <p><b>Warning</b></p>
<p>This store is part of an <b>experimental feature</b>.</p>
<p>To use this store, make sure the <b></b>mounted-ssh-store experimental feature is enabled. For example, include the following in <b></b>nix.conf:</p>

<pre>extra-experimental-features = mounted-ssh-store
</pre> <p><b>Store URL format</b>: mounted-ssh-ng://[username@]hostname</p>
<p>Experimental store type that allows full access to a Nix store on a remote machine, and additionally requires that store be mounted in the local file system.</p>
<p>The mounting of that store is not managed by Nix, and must by managed manually. It could be accomplished with SSHFS or NFS, for example.</p>
<p>The local file system is used to optimize certain operations. For example, rather than serializing Nix archives and sending over the Nix channel, we can directly access the file system data via the mount-point.</p>
<p>The local file system is also used to make certain operations possible that wouldn’t otherwise be. For example, persistent GC roots can be created if they reside on the same file system as the remote store: the remote side will create the symlinks necessary to avoid race conditions.</p> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>base64-ssh-public-host-key</dd>
<dd>The public host key of the remote machine.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compress</dd>
<dd>Whether to enable SSH compression.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log</dd>
<dd>directory where Nix stores log files.</dd> 
 
<dd><b>Default:</b> /nix/var/log/nix</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connection-age</dd>
<dd>Maximum age of a connection before it is closed.</dd> 
 
<dd><b>Default:</b> 4294967295</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connections</dd>
<dd>Maximum number of concurrent connections to the Nix daemon.</dd> 
 
<dd><b>Default:</b> 1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>real</dd>
<dd>Physical path of the Nix store.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remote-program</dd>
<dd>Path to the nix-daemon executable on the remote machine.</dd> 
 
<dd><b>Default:</b> nix-daemon</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remote-store</dd>
<dd><b>Store URL</b> to be used on the remote machine. The default is auto (i.e. use the Nix daemon or /nix/store directly).</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>root</dd>
<dd>Directory prefixed to all other paths.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ssh-key</dd>
<dd>Path to the SSH private key used to authenticate to the remote machine.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>state</dd>
<dd>Directory where Nix stores state.</dd> 
 
<dd><b>Default:</b> /dummy</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Experimental SSH Store</h2>
<p><b>Store URL format</b>: ssh-ng://[username@]hostname[:port]</p>
<p>Experimental store type that allows full access to a Nix store on a remote machine.</p> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>base64-ssh-public-host-key</dd>
<dd>The public host key of the remote machine.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compress</dd>
<dd>Whether to enable SSH compression.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connection-age</dd>
<dd>Maximum age of a connection before it is closed.</dd> 
 
<dd><b>Default:</b> 4294967295</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connections</dd>
<dd>Maximum number of concurrent connections to the Nix daemon.</dd> 
 
<dd><b>Default:</b> 1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remote-program</dd>
<dd>Path to the nix-daemon executable on the remote machine.</dd> 
 
<dd><b>Default:</b> nix-daemon</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remote-store</dd>
<dd><b>Store URL</b> to be used on the remote machine. The default is auto (i.e. use the Nix daemon or /nix/store directly).</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ssh-key</dd>
<dd>Path to the SSH private key used to authenticate to the remote machine.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>HTTP Binary Cache Store</h2>
<p><b>Store URL format</b>: http://..., https://...</p>
<p>This store allows a binary cache to be accessed via the HTTP protocol.</p> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>compression</dd>
<dd>NAR compression method. One of: xz, bzip2, gzip, zstd, none, br, compress, grzip, lrzip, lz4, lzip, lzma or lzop. To use a particular compression method Nix has to be built with a version of libarchive that natively supports that compression algorithm.</dd> 
 
<dd><b>Default:</b> xz</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compression-level</dd>
<dd>The <i>preset level</i> to be used when compressing NARs. The meaning and accepted values depend on the compression method selected. -1 specifies that the default compression level should be used.</dd> 
 
<dd><b>Default:</b> -1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>index-debug-info</dd>
<dd>Whether to index DWARF debug info files by build ID. This allows <b></b>dwarffs to fetch debug info on demand</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>local-nar-cache</dd>
<dd>Path to a local cache of NARs fetched from this binary cache, used by commands such as nix store cat.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log-compression</dd>
<dd>Compression method for log/* files. It is recommended to use a compression method supported by most web browsers (e.g. brotli).</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ls-compression</dd>
<dd>Compression method for .ls files.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>narinfo-compression</dd>
<dd>Compression method for .narinfo files.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>parallel-compression</dd>
<dd>Enable multi-threaded compression of NARs. This is currently only available for xz and zstd.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-key</dd>
<dd>Path to the secret key used to sign the binary cache.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-keys</dd>
<dd>List of comma-separated paths to the secret keys used to sign the binary cache.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>tls-certificate</dd>
<dd>Path to an optional TLS client certificate in PEM format.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>tls-private-key</dd>
<dd>Path to an optional TLS client certificate private key in PEM format.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>write-nar-listing</dd>
<dd>Whether to write a JSON file that lists the files in each NAR.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Local Binary Cache Store</h2>
<p><b>Store URL format</b>: file://<i>path</i></p>
<p>This store allows reading and writing a binary cache stored in <i>path</i> in the local filesystem. If <i>path</i> does not exist, it will be created.</p>
<p>For example, the following builds or downloads nixpkgs#hello into the local store and then copies it to the binary cache in /tmp/binary-cache:</p>

<pre># nix copy --to file:///tmp/binary-cache nixpkgs#hello
</pre> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>compression</dd>
<dd>NAR compression method. One of: xz, bzip2, gzip, zstd, none, br, compress, grzip, lrzip, lz4, lzip, lzma or lzop. To use a particular compression method Nix has to be built with a version of libarchive that natively supports that compression algorithm.</dd> 
 
<dd><b>Default:</b> xz</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compression-level</dd>
<dd>The <i>preset level</i> to be used when compressing NARs. The meaning and accepted values depend on the compression method selected. -1 specifies that the default compression level should be used.</dd> 
 
<dd><b>Default:</b> -1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>index-debug-info</dd>
<dd>Whether to index DWARF debug info files by build ID. This allows <b></b>dwarffs to fetch debug info on demand</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>local-nar-cache</dd>
<dd>Path to a local cache of NARs fetched from this binary cache, used by commands such as nix store cat.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>parallel-compression</dd>
<dd>Enable multi-threaded compression of NARs. This is currently only available for xz and zstd.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-key</dd>
<dd>Path to the secret key used to sign the binary cache.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-keys</dd>
<dd>List of comma-separated paths to the secret keys used to sign the binary cache.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>write-nar-listing</dd>
<dd>Whether to write a JSON file that lists the files in each NAR.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Local Daemon Store</h2>
<p><b>Store URL format</b>: daemon, unix://<i>path</i></p>
<p>This store type accesses a Nix store by talking to a Nix daemon listening on the Unix domain socket <i>path</i>. The store pseudo-URL daemon is equivalent to unix:///nix/var/nix/daemon-socket/socket.</p> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>log</dd>
<dd>directory where Nix stores log files.</dd> 
 
<dd><b>Default:</b> /nix/var/log/nix</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connection-age</dd>
<dd>Maximum age of a connection before it is closed.</dd> 
 
<dd><b>Default:</b> 4294967295</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connections</dd>
<dd>Maximum number of concurrent connections to the Nix daemon.</dd> 
 
<dd><b>Default:</b> 1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>real</dd>
<dd>Physical path of the Nix store.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>root</dd>
<dd>Directory prefixed to all other paths.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>state</dd>
<dd>Directory where Nix stores state.</dd> 
 
<dd><b>Default:</b> /dummy</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Local Store</h2>
<p><b>Store URL format</b>: local, <i>root</i></p>
<p>This store type accesses a Nix store in the local filesystem directly (i.e. not via the Nix daemon). <i>root</i> is an absolute path that is prefixed to other directories such as the Nix store directory. The store pseudo-URL local denotes a store that uses / as its root directory.</p>
<p>A store that uses a <i>root</i> other than / is called a <i>chroot</i> <i>store</i>. With such stores, the store directory is “logically” still /nix/store, so programs stored in them can only be built and executed by chroot-ing into <i>root</i>. Chroot stores only support building and running on Linux when <b></b>mount namespaces and <b></b>user namespaces are enabled.</p>
<p>For example, the following uses /tmp/root as the chroot environment to build or download nixpkgs#hello and then execute it:</p>

<pre># nix run --store /tmp/root nixpkgs#hello
Hello, world!
</pre>
<p>Here, the “physical” store location is /tmp/root/nix/store, and Nix’s store metadata is in /tmp/root/nix/var/nix/db.</p>
<p>It is also possible, but not recommended, to change the “logical” location of the Nix store from its default of /nix/store. This makes it impossible to use default substituters such as https://cache.nixos.org/, and thus you may have to build everything locally. Here is an example:</p>

<pre># nix build --store 'local?store=/tmp/my-nix/store&amp;state=/tmp/my-nix/state&amp;log=/tmp/my-nix/log' nixpkgs#hello
</pre> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>build-dir</dd>
<dd>The directory on the host, in which derivations’ temporary build directories are created.</dd> 
 
<dd>If not set, Nix will use the builds subdirectory of its configured state directory.</dd> 
 
<dd>Note that builds are often performed by the Nix daemon, so its build-dir applies.</dd> 
 
<dd>Nix will create this directory automatically with suitable permissions if it does not exist. Otherwise its permissions must allow all users to traverse the directory (i.e. it must have o+x set, in unix parlance) for non-sandboxed builds to work correctly.</dd> 
 
<dd>This is also the location where <b></b>--keep-failed leaves its files.</dd> 
 
<dd>If Nix runs without sandbox, or if the platform does not support sandboxing with bind mounts (e.g. macOS), then the <b></b>builder’s environment will contain this directory, instead of the virtual location <b></b>sandbox-build-dir.</dd><dd><b>Warning</b></dd> 
 
<dd>build-dir must not be set to a world-writable directory. Placing temporary build directories in a world-writable place allows other users to access or modify build data that is currently in use. This alone is merely an impurity, but combined with another factor this has allowed malicious derivations to escape the build sandbox.</dd>
<dd>See also the global <b></b>build-dir setting.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ignore-gc-delete-failure</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>local-overlay-store experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = local-overlay-store
ignore-gc-delete-failure = ...
</pre> <dl> 
 
<dd>Whether to ignore failures when deleting items with the garbage collector.</dd> 
 
<dd>Normally the garbage collector will fail with an error if the nix daemon cannot delete a file, with this setting such errors will only be printed as warnings.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log</dd>
<dd>directory where Nix stores log files.</dd> 
 
<dd><b>Default:</b> /nix/var/log/nix</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>read-only</dd>
<dd>Allow this store to be opened when its <b>database</b> is on a read-only filesystem.</dd> 
 
<dd>Normally Nix attempts to open the store database in read-write mode, even for querying (when write access is not needed), causing it to fail if the database is on a read-only filesystem.</dd> 
 
<dd>Enable read-only mode to disable locking and open the SQLite database with the <b></b>immutable parameter set.</dd><dd><b>Warning</b> Do not use this unless the filesystem is read-only.</dd> 
 
<dd>Using it when the filesystem is writable can cause incorrect query results or corruption errors if the database is changed by another process. While the filesystem the database resides on might appear to be read-only, consider whether another user or system might have write access to it.</dd>
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>real</dd>
<dd>Physical path of the Nix store.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>require-sigs</dd>
<dd>Whether store paths copied into this store should have a trusted signature.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>root</dd>
<dd>Directory prefixed to all other paths.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>state</dd>
<dd>Directory where Nix stores state.</dd> 
 
<dd><b>Default:</b> /dummy</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-roots-daemon</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>local-overlay-store experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = local-overlay-store
use-roots-daemon = ...
</pre> <dl> 
 
<dd>Whether to request garbage collector roots from an external daemon.</dd> 
 
<dd>When enabled, the garbage collector connects to a Unix domain socket at <b></b>&lt;state-dir&gt;/gc-roots-socket/socket to discover additional roots that should not be collected. This is useful when the Nix daemon runs without root privileges and cannot scan /proc for runtime roots.</dd> 
 
<dd>The daemon can be started with <b></b>nix store roots-daemon.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>S3 Binary Cache Store</h2>
<p><b>Store URL format</b>: s3://<i>bucket-name</i></p>
<p>This store allows reading and writing a binary cache stored in an AWS S3 (or S3-compatible service) bucket. This store shares many idioms with the <b>HTTP Binary Cache Store</b>.</p>
<p>For AWS S3, the binary cache URL for a bucket named example-nix-cache will be exactly <i>s3://example-nix-cache</i>. For S3 compatible binary caches, consult that cache’s documentation.</p> <h3>Anonymous reads to your S3-compatible binary cache</h3> <p>If your binary cache is publicly accessible and does not require authentication, it is simplest to use the [HTTP Binary Cache Store] rather than S3 Binary Cache Store with <i>https://example-nix-cache.s3.amazonaws.com</i> instead of <i>s3://example-nix-cache</i>.</p> <p>Your bucket will need a <b>bucket policy</b> like the following to be accessible:</p>

<pre>{
    &quot;Id&quot;: &quot;DirectReads&quot;,
    &quot;Version&quot;: &quot;2012-10-17&quot;,
    &quot;Statement&quot;: [
        {
            &quot;Sid&quot;: &quot;AllowDirectReads&quot;,
            &quot;Action&quot;: [
                &quot;s3:GetObject&quot;,
                &quot;s3:GetBucketLocation&quot;,
                &quot;s3:ListBucket&quot;
            ],
            &quot;Effect&quot;: &quot;Allow&quot;,
            &quot;Resource&quot;: [
                &quot;arn:aws:s3:::example-nix-cache&quot;,
                &quot;arn:aws:s3:::example-nix-cache/*&quot;
            ],
            &quot;Principal&quot;: &quot;*&quot;
        }
    ]
}
</pre> <h3>Authentication</h3>
<p>Nix will use the <b>default credential provider chain</b> for authenticating requests to Amazon S3.</p>
<p>Note that this means Nix will read environment variables and files with different idioms than with Nix’s own settings, as implemented by the AWS SDK. Consult the documentation linked above for further details.</p> <h3>Authenticated reads to your S3 binary cache</h3>
<p>Your bucket will need a bucket policy allowing the desired users to perform the s3:GetObject, s3:GetBucketLocation, and s3:ListBucket actions on all objects in the bucket. The <b>anonymous policy given above</b> can be updated to have a restricted Principal to support this.</p> <h3>Authenticated writes to your S3-compatible binary cache</h3>
<p>Your account will need an IAM policy to support uploading to the bucket:</p>

<pre>{
  &quot;Version&quot;: &quot;2012-10-17&quot;,
  &quot;Statement&quot;: [
    {
      &quot;Sid&quot;: &quot;UploadToCache&quot;,
      &quot;Effect&quot;: &quot;Allow&quot;,
      &quot;Action&quot;: [
        &quot;s3:AbortMultipartUpload&quot;,
        &quot;s3:GetBucketLocation&quot;,
        &quot;s3:GetObject&quot;,
        &quot;s3:ListBucket&quot;,
        &quot;s3:ListBucketMultipartUploads&quot;,
        &quot;s3:ListMultipartUploadParts&quot;,
        &quot;s3:PutObject&quot;
      ],
      &quot;Resource&quot;: [
        &quot;arn:aws:s3:::example-nix-cache&quot;,
        &quot;arn:aws:s3:::example-nix-cache/*&quot;
      ]
    }
  ]
}
</pre> <h3>Examples</h3>
<p>With bucket policies and authentication set up as described above, uploading works via <b></b>nix copy (experimental).</p>
<dl> 
<dt>•</dt> 
<dd>To upload with a specific credential profile for Amazon S3:</dd>
</dl>

<pre>$ nix copy nixpkgs.hello \
--to 's3://example-nix-cache?profile=cache-upload&amp;region=eu-west-2'
</pre>
<dl> 
<dt>•</dt> 
<dd>To upload to an S3-compatible binary cache:</dd>
</dl>

<pre>$ nix copy nixpkgs.hello --to \
's3://example-nix-cache?profile=cache-upload&amp;scheme=https&amp;endpoint=minio.example.com'
</pre> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>addressing-style</dd>
<dd>The S3 addressing style to use. auto (default) uses virtual-hosted-style for standard AWS endpoints and path-style for custom endpoints; bucket names containing dots automatically fall back to path-style to avoid TLS certificate errors. path forces path-style addressing (deprecated by AWS). virtual forces virtual-hosted-style addressing (bucket names must not contain dots).</dd> 
 
<dd><b>Default:</b> auto</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compression</dd>
<dd>NAR compression method. One of: xz, bzip2, gzip, zstd, none, br, compress, grzip, lrzip, lz4, lzip, lzma or lzop. To use a particular compression method Nix has to be built with a version of libarchive that natively supports that compression algorithm.</dd> 
 
<dd><b>Default:</b> xz</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compression-level</dd>
<dd>The <i>preset level</i> to be used when compressing NARs. The meaning and accepted values depend on the compression method selected. -1 specifies that the default compression level should be used.</dd> 
 
<dd><b>Default:</b> -1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>endpoint</dd>
<dd>The S3 endpoint to use. When empty (default), uses AWS S3 with region-specific endpoints. For S3-compatible services such as MinIO, set this to your service’s endpoint.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>index-debug-info</dd>
<dd>Whether to index DWARF debug info files by build ID. This allows <b></b>dwarffs to fetch debug info on demand</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>local-nar-cache</dd>
<dd>Path to a local cache of NARs fetched from this binary cache, used by commands such as nix store cat.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log-compression</dd>
<dd>Compression method for log/* files. It is recommended to use a compression method supported by most web browsers (e.g. brotli).</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ls-compression</dd>
<dd>Compression method for .ls files.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>multipart-chunk-size</dd>
<dd>The size (in bytes) of each part in multipart uploads. Must be at least 5 MiB (AWS S3 requirement). Larger chunk sizes reduce the number of requests but use more memory. Default is 5 MiB.</dd> 
 
<dd><b>Default:</b> 5242880</dd> 
 
<dd><b>Deprecated alias:</b> buffer-size</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>multipart-threshold</dd>
<dd>The minimum file size (in bytes) for using multipart uploads. Files smaller than this threshold will use regular PUT requests. Default is 100 MiB. Only takes effect when multipart-upload is enabled.</dd> 
 
<dd><b>Default:</b> 104857600</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>multipart-upload</dd>
<dd>Whether to use multipart uploads for large files. When enabled, files exceeding the multipart threshold will be uploaded in multiple parts, which is required for files larger than 5 GiB and can improve performance and reliability for large uploads.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>narinfo-compression</dd>
<dd>Compression method for .narinfo files.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>parallel-compression</dd>
<dd>Enable multi-threaded compression of NARs. This is currently only available for xz and zstd.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>profile</dd>
<dd>The name of the AWS configuration profile to use. By default Nix uses the default profile.</dd> 
 
<dd><b>Default:</b> default</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>region</dd>
<dd>The region of the S3 bucket. If your bucket is not in us-east-1, you should always explicitly specify the region parameter.</dd> 
 
<dd><b>Default:</b> us-east-1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>scheme</dd>
<dd>The scheme used for S3 requests, https (default) or http. This option allows you to disable HTTPS for binary caches which don’t support it.</dd><dd><b>Note</b></dd> 
 
<dd>HTTPS should be used if the cache might contain sensitive information.</dd>
<dd><b>Default:</b> https</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-key</dd>
<dd>Path to the secret key used to sign the binary cache.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-keys</dd>
<dd>List of comma-separated paths to the secret keys used to sign the binary cache.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>storage-class</dd>
<dd>The S3 storage class to use for uploaded objects. When not set (default), uses the bucket’s default storage class. Valid values include:</dd></dl> <ul> <li>STANDARD (default, frequently accessed data)  </li> <li>REDUCED_REDUNDANCY (less frequently accessed data)  </li> <li>STANDARD_IA (infrequent access)  </li> <li>ONEZONE_IA (infrequent access, single AZ)  </li> <li>INTELLIGENT_TIERING (automatic cost optimization)  </li> <li>GLACIER (archival with retrieval times in minutes to hours)  </li> <li>DEEP_ARCHIVE (long-term archival with 12-hour retrieval)  </li> <li>GLACIER_IR (instant retrieval archival)</li>
</ul> <dl> 
 
<dd>See AWS S3 documentation for detailed storage class descriptions and pricing: <i>https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html</i></dd> 
 
<dd><b>Default:</b> ``</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>tls-certificate</dd>
<dd>Path to an optional TLS client certificate in PEM format.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>tls-private-key</dd>
<dd>Path to an optional TLS client certificate private key in PEM format.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>write-nar-listing</dd>
<dd>Whether to write a JSON file that lists the files in each NAR.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>SSH Store</h2>
<p><b>Store URL format</b>: ssh://[username@]hostname[:port]</p>
<p>This store type allows limited access to a remote store on another machine via SSH.</p> <h3>Settings</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>base64-ssh-public-host-key</dd>
<dd>The public host key of the remote machine.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compress</dd>
<dd>Whether to enable SSH compression.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log-fd</dd>
<dd>file descriptor to which SSH’s stderr is connected</dd> 
 
<dd><b>Default:</b> -1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-connections</dd>
<dd>Maximum number of concurrent SSH connections.</dd> 
 
<dd><b>Default:</b> 1</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>path-info-cache-size</dd>
<dd>Size of the in-memory store path metadata cache.</dd> 
 
<dd><b>Default:</b> 65536</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>priority</dd>
<dd>Priority of this store when used as a <b>substituter</b>. A lower value means a higher priority.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remote-program</dd>
<dd>Path to the nix-store executable on the remote machine.</dd> 
 
<dd><b>Default:</b> nix-store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>remote-store</dd>
<dd><b>Store URL</b> to be used on the remote machine. The default is auto (i.e. use the Nix daemon or /nix/store directly).</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ssh-key</dd>
<dd>Path to the SSH private key used to authenticate to the remote machine.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>Logical location of the Nix store, usually /nix/store. Note that you can only copy store paths between stores if they have the same store setting.</dd> 
 
<dd><b>Default:</b> /nix/store</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>Optional <b>system features</b> available on the system this store uses to build derivations.</dd> 
 
<dd>Example: &quot;kvm&quot;</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted</dd>
<dd>Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the <b></b>trusted-public-keys setting.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>want-mass-query</dd>
<dd>Whether this store can be queried efficiently for path validity when used as a <b>substituter</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl> <h2>Options</h2> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
