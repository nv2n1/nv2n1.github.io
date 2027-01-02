---
title: "File::Util::Interface::Classic(3)"
name: "file-util-interface-classic"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-util-interface-classic/"
description: "File::Util::Interface::Classic – Legacy call interface to File::Util"
---

<p>File::Util::Interface::Classic – Legacy call interface to File::Util</p> <h2>VERSION</h2>
<p>version 4.201720</p> <h2>DESCRIPTION</h2>
<p>Provides a classic interface for argument passing to and between the public and private methods of File::Util. It is as a subclass for File::Util developers that want to use it, and provides some base methods that are inherited by File::Util::Interface::Modern, but the _remove_opts method is overridden in that namespace, whose more progressive version of that method supports both ::Classic and ::Modern call syntaxes.</p>
<p>Users, don't use this module by itself. It is intended for internal use only.</p>
