---
title: "gh-codespace-delete(1)"
name: "gh-codespace-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-delete/"
description: "gh-codespace-delete – Delete codespaces"
---

<p>gh-codespace-delete – Delete codespaces</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete codespaces based on selection criteria.</p>

<p>All codespaces for the authenticated user can be deleted, as well as codespaces for a specific repository. Alternatively, only codespaces older than N days can be deleted.</p>

<p>Organization administrators may delete any codespace billed to the organization.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Delete all codespaces  </dd> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>--days</b> <b>&lt;N&gt; (default 0)</b></dt> 
<dd>Delete codespaces older than N days  </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Skip confirmation for codespaces that contain unsaved changes  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;login&gt;</b></dt> 
<dd>The login handle of the organization (admin-only)  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;username&gt;</b></dt> 
<dd>The username to delete codespaces for (used with --org)   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
