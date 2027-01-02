---
title: "CiderWebmail::Controller::Root(3)"
name: "ciderwebmail-controller-root"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-controller-root/"
description: "CiderWebmail::Controller::Root – Root Controller for CiderWebmail"
---

<p>CiderWebmail::Controller::Root – Root Controller for CiderWebmail</p> <h2>DESCRIPTION</h2>
<p>[enter your description here]</p> <h2>METHODS</h2> <h3>auto</h3>
<p>Only logged in users may use this product.</p> <h3>login</h3>
<p>Login action. Private action that auto forwards to so we can prepend it do a login on any URI and on successful login show the requested page.</p> <h3>logout</h3>
<p>Logout action: drops the current session and logs out the user. Redirects to / so we can start a new session.</p> <h3>index</h3>
<p>Redirect to the INBOX view</p> <h3>mailboxes</h3>
<p>Lists the folders of this user. Used by AJAX to update the folder tree.</p> <h3>create_folder</h3>
<p>Create a top level folder</p> <h3>error</h3>
<p>Display an error message found on the stash</p> <h3>render</h3>
<p>Attempt to render a view, if needed.</p> <h3>end</h3>
<p>Cleanup after a request is rendered</p> <h2>AUTHOR</h2>
<p>Stefan Seifert Mathias Reitinger &lt;mathias.reitinger@loop0.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
