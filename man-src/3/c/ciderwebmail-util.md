---
title: "CiderWebmail::Util(3)"
name: "ciderwebmail-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-util/"
description: "CiderWebmail::Util"
---

<h2>FUNCTIONS</h2> <h3>add_foldertree_uris($c, {folders =&gt; $folder_tree, path =&gt; 'folder/path', uris =&gt; [{action =&gt; 'view', uri =&gt; 'view_folder'}, ...]})</h3>
<p>Adds some URIs to a folder tree.</p> <h3>add_foldertree_icons($c, {folders =&gt; $folder_tree})</h3>
<p>Adds some icons to a folder tree.</p> <h3>uri_mask_folder_path($path)</h3>
<p>Mask all slashes in folder path for use in URIs.</p> <h3>add_foldertree_to_stash($c)</h3>
<p>Gets a folder tree and folders hash from the model, adds 'view' uris and puts them on the stash.</p> <h3>send_foldertree_update($c)</h3>
<p>Common function to reply to a request with a new folder tree. Used in AJAX commands.</p> <h3>filter_unusable_addresses(@addresses)</h3>
<p>Filters a list of addresses (string or Email::Address::XS) to get rid of stuff like 'undisclosed-recipients:'</p> <h3>message_group_name</h3>
<p>formats a date/subject/address for message-grouping for examples it removes (re:|fwd:) from subjects</p> <h3>encrypt({ string =&gt; $string })</h3>
<p>encrypt a string</p> <h3>decrypt({ string =&gt; $string })</h3>
<p>decrypt a string</p> <h3><b>get_key()</b></h3>
<p>gets the server-side encryption key if no key exists one will be created</p>
