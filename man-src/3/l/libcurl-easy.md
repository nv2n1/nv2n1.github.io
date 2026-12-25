---

title: "libcurl-easy(3)"
name: "libcurl-easy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-easy/"
description: "libcurl-easy – easy interface overview"
---

<p>libcurl-easy – easy interface overview</p> <h2>DESCRIPTION</h2>
<p>When using libcurl's &quot;easy&quot; interface you init your session and get a handle (often referred to as an &quot;easy handle&quot;), which you use as input to the easy interface functions you use. Use <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i> to get the handle.</p>
<p>You continue by setting all the options you want in the upcoming transfer, the most important among them is the URL itself (you cannot transfer anything without a specified URL). You might want to set some callbacks as well that are called from the library when data is available etc. For example <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>. <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> is used for all this.</p>
<p><i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> is the only option you really must set, as otherwise there can be no transfer. Another commonly used option is <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i> that helps you see what libcurl is doing under the hood, which is useful when debugging for example. The <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> man page has a full index of the over 300 available options.</p>
<p>If you at any point would like to blank all previously set options for a single easy handle, you can call <i><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a>(3)</i> and you can also make a clone of an easy handle (with all its set options) using <i><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a>(3)</i>.</p>
<p>When all is setup, you tell libcurl to perform the transfer using <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i>. It performs the entire transfer operation and does not return until it is done (successfully or not).</p>
<p>After the transfer has been made, you can set new options and make another transfer, or if you are done, cleanup the session by calling <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i>. If you want persistent connections, you do not cleanup immediately, but instead run ahead and perform other transfers using the same easy handle.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-multi/">libcurl-multi</a></b>(3)</p>
