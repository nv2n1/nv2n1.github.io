---

title: "xdg-email(1)"
name: "xdg-email"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-email/"
description: "xdg-email – command line tool for sending mail using the user's preferred e-mail composer"
---

<p>xdg-email – command line tool for sending mail using the user's preferred e-mail composer</p> <h2>SYNOPSIS</h2>
<p>xdg-email [--utf8] [--cc address] [--bcc address] [--subject text] [--body text] [--attach file] [mailto-uri | address(es)]</p><p>xdg-email {--help | --manual | --version}</p><h2>DESCRIPTION</h2>
<p>xdg-email opens the user's preferred e-mail composer in order to send a mail to <i>address(es)</i> or <i>mailto-uri</i>. RFC2368 defines mailto: URIs. xdg-email limits support to, cc, subject and body fields in <i>mailto-uri</i>, all other fields are silently ignored. <i>address(es)</i> must follow the syntax of RFC822. Multiple addresses may be provided as separate arguments.</p>
<p>All information provided on the command line is used to prefill corresponding fields in the user's e-mail composer. The user will have the opportunity to change any of this information before actually sending the e-mail.</p>
<p>xdg-email is for use inside a desktop session only. It is not recommended to use xdg-email as root.</p> <h2>OPTIONS</h2>
<p><b>--utf8</b></p>
<p>Indicates that all command line options that follow are in utf8. Without this option, command line options are expected to be encoded according to locale. If the locale already specifies utf8 this option has no effect. This option does not affect mailto URIs that are passed on the command line.</p>
<p><b>--cc</b> <i>address</i></p>
<p>Specify a recipient to be copied on the e-mail.</p>
<p><b>--bcc</b> <i>address</i></p>
<p>Specify a recipient to be blindly copied on the e-mail.</p>
<p><b>--subject</b> <i>text</i></p>
<p>Specify a subject for the e-mail.</p>
<p><b>--body</b> <i>text</i></p>
<p>Specify a body for the e-mail. Since the user will be able to make changes before actually sending the e-mail, this can be used to provide the user with a template for the e-mail. <i>text</i> may contain linebreaks.</p>
<p><b>--attach</b> <i>file</i></p>
<p>Specify an attachment for the e-mail. <i>file</i> must point to an existing file.</p><p>Some e-mail applications require the file to remain present after xdg-email returns.</p> <p><b>--help</b></p>
<p>Show command synopsis.</p>
<p><b>--manual</b></p>
<p>Show this manual page.</p>
<p><b>--version</b></p>
<p>Show the xdg-utils version information.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>xdg-email honours the following environment variables:</p>
<p>XDG_UTILS_DEBUG_LEVEL</p>
<p>Setting this environment variable to a non-zero numerical value makes xdg-email do more verbose reporting on stderr. Setting a higher value increases the verbosity.</p> <h2>EXIT CODES</h2>
<p>An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:</p>
<p><b>1</b></p>
<p>Error in command line syntax.</p>
<p><b>2</b></p>
<p>One of the files passed on the command line did not exist.</p>
<p><b>3</b></p>
<p>A required tool could not be found.</p>
<p><b>4</b></p>
<p>The action failed.</p>
<p><b>5</b></p>
<p>No permission to read one of the files passed on the command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-open/">xdg-open</a></b>(1), <b><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></b>(1), <b>MIME applications associations specification</b>[1], <b>RFC 6068 - The 'mailto' URI Scheme</b>[2]</p> <h2>EXAMPLES</h2> <pre>xdg-email 'Jeremy White &lt;jwhite@example.com&gt;'</pre>  <pre>xdg-email --attach /tmp/logo.png \
          --subject 'Logo contest' \
          --body 'Attached you find the logo for the contest.' \
          'jwhite@example.com'</pre>  <pre>xdg-email --subject 'Your password is about to expire' \
          'jwhite@example.com' 'bastian@example.com' 'whipple@example.com'</pre>  <h2>AUTHORS</h2>
<p><b>Kevin Krammer</b></p>
<p>Author.</p>
<p><b>Jeremy White</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>MIME applications associations specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/mime-apps-spec/</p>
<dl> 
<dt> 2.</dt> 
<dd>RFC 6068 - The 'mailto' URI Scheme</dd>
</dl>
<p>https://tools.ietf.org/html/rfc6068</p>
