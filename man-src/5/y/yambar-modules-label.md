---
title: "yambar-modules-label(5)"
name: "yambar-modules-label"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-label/"
description: "label – This module renders the provided content particle"
---

<p>label – This module renders the provided <i>content</i> particle</p> <h2>DESCRIPTION</h2>
<p>This module renders the provided <i>content</i> particle, but provides no additional data.</p> <h2>TAGS</h2>
<p>None</p> <h2>CONFIGURATION</h2>
<p>No additional attributes supported, only the generic ones (see <b>GENERIC CONFIGURATION</b> in <b>yambar-modules</b>(5))</p> <h2>EXAMPLES</h2> <pre>bar:
  left:
    - label:
        content: {string: {text: hello world}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
