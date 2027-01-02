---
title: "smcd-ueid(8)"
name: "smcd-ueid"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcd-ueid/"
description: "smcd-ueid – Manage user defined EIDs"
---

<p>smcd-ueid – Manage user defined EIDs</p>
<p>smcr-ueid - Manage user defined EIDs</p>

 <h2>SYNOPSIS</h2>
<p>smcd [ OPTIONS ] ueid { show | add | del | flush | help }</p><p>smcr [ OPTIONS ] ueid { show | add | del | flush | help }</p><h2>DESCRIPTION</h2>
<p>Use the <b>smcd ueid</b> and <b>smcr ueid</b> commands to manage user defined enterprise IDs (EIDs).</p>
 <h3>smcd,smcr ueid show</h3>
<p>show all user defined EID entries</p>
 <h3>smcd,smcr ueid add [ueid]</h3>
<p>add an entry with the specified EID</p>
<p>For [ueid], specify up to 32 uppercase alphabetic characters (A-Z), numerals (0-9), hyphens (-), and dots (.). The first character must be alphanumeric, and dots must not be consecutive. An invalid [ueid] is rejected.</p>
 <h3>smcd,smcr ueid del [ueid]</h3>
<p>delete the specified user defined EID</p>
 <h3>smcd,smcr ueid flush</h3>
<p>delete all user defined EIDs</p>

 <h2>EXAMPLES</h2>
<p>1. Add a user defined EID <br/> <b># smcd ueid add LOCATION-WEST</b></p>

<p>2. Show the user defined EIDs <br/> <b># smcd ueid show</b> <br/> <b>LOCATION-WEST</b> <br/> <b>LOCAL-WEST</b></p>

 <h2>SEE ALSO</h2>
<p><b>smcd</b>(8), <b>smcr</b>(8)</p>
