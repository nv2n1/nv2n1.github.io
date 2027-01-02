---
title: "CiderWebmail::Controller::Managesieve(3)"
name: "ciderwebmail-controller-managesieve"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-controller-managesieve/"
description: "CiderWebmail::Controller::Managesieve"
---

<h3>setup</h3>
<p>load sieve script list from server</p> <h3>save</h3>
<p>save a managescript save to the server the following variables need to be set on the stash:</p>
<p>sieve_script_name =&gt; name of the script on the server. if it does not exist it will be created. if it does exist it will be overwritten sieve_script_content =&gt; sieve script to save sieve_script_status =&gt; if set to to 'active' the script will be marked as 'active' on the server, this will disable all other scripts. <br/> if set to to 'inactive' the script will be marked as 'inactive' on the server.</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
