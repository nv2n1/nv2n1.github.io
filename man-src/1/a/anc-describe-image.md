---
title: "anc-describe-image(1)"
name: "anc-describe-image"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-describe-image/"
description: "anc-describe-image – describes the description of cloud images available for deployment from the Atlantic.Net Cloud."
---

<p>anc-describe-image – describes the description of cloud images available for deployment from the Atlantic.Net Cloud.</p> <h2>DESCRIPTION</h2>
<p>anc-describe-image This method enables the client to retrieve the description of all available cloud images or the description of a specific cloud image by providing the image id (e.g. ubuntu-14.04_64bit)</p> <h2>SYNOPSIS</h2>
<p>anc-describe-image [Format=[json|xml]] imageid=[Image ID]</p><p>INPUT</p><p>Format=[json|xml] The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is JSON.</p><p>imageid=[Image ID] An imageid taken from the anc-describe-image function or 'all' to utilize all available images.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
