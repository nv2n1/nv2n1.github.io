---
title: "npm-shrinkwrap-json(5)"
name: "npm-shrinkwrap-json"
section: "5"
letter: "n"
url: "/docs/linux/man/5-npm-shrinkwrap-json/"
description: "npm-shrinkwrap.json"
---

<p><b>npm-shrinkwrap.json</b></p> <h2>Description</h2>
<p><b>npm-shrinkwrap.json</b> is a file created by <b>npm shrinkwrap</b>. <br/> It is identical to <b>package-lock.json</b>, with one major caveat: Unlike <b>package-lock.json</b>, <br/> <b>npm-shrinkwrap.json</b> may be included when publishing a package.</p>
<p>The recommended use-case for <b>npm-shrinkwrap.json</b> is applications deployed through the publishing process on the registry: for example, daemons and command-line tools intended as global installs or <b>devDependencies</b>. <br/> It's strongly discouraged for library authors to publish this file, since that would prevent end users from having control over transitive dependency updates.</p>
<p>If both <b>package-lock.json</b> and <b>npm-shrinkwrap.json</b> are present in a package root, <b>npm-shrinkwrap.json</b> will be preferred over the <b>package-lock.json</b> file.</p>
<p>For full details and description of the <b>npm-shrinkwrap.json</b> file format, refer to the manual page for package-lock.json.</p> <h2>See also</h2> <ul> <li>npm shrinkwrap</li> <li>package-lock.json</li> <li>package.json</li> <li>npm install  </li>
</ul>
