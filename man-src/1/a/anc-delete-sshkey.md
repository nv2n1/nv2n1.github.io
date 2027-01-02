---
title: "anc-delete-sshkey(1)"
name: "anc-delete-sshkey"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-delete-sshkey/"
description: "anc-delete-sshkey – deletes a SSH key from your account."
---

<p>anc-delete-sshkey - deletes a SSH key from your account.</p> <h2>DESCRIPTION</h2>
<p>anc-delete-sshkey deletes a SSH key from your account.</p> <h2>SYNOPSIS</h2>
<p>anc-delete-sshkey Format=[json|xml] key_id=[id of key]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>key_id=[id of key] - The ID of the SSH Key you wish to delete. ie: nf1pu3gah. This ID can be obtained by calling list-sshkeys and selecting the value of parameter key_id. Multiple key_ids should be comma separated with no spaces.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
