---

title: "misc_conv(3)"
name: "misc_conv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc_conv/"
description: "misc_conv – text based conversation function"
---

<p>misc_conv – text based conversation function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_misc.h&gt;
int misc_conv(int num_msg,
    const struct pam_message **msgm,
    struct pam_response **response,
    void *appdata_ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>misc_conv</b> function is part of <b>libpam_misc</b> and not of the standard <b>libpam</b> library. This function will prompt the user with the appropriate comments and obtain the appropriate inputs as directed by authentication modules.</p>
<p>In addition to simply slotting into the appropriate <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3), this function provides some time-out facilities. The function exports five variables that can be used by an application programmer to limit the amount of time this conversation function will spend waiting for the user to type something. The five variables are as follows:</p>
<p>time_t pam_misc_conv_warn_time;</p>
<p>This variable contains the <i>time</i> (as returned by <b><a href="/docs/linux/man/2-time/">time</a></b>(2)) that the user should be first warned that the clock is ticking. By default it has the value 0, which indicates that no such warning will be given. The application may set its value to sometime in the future, but this should be done prior to passing control to the <i>Linux-PAM</i> library.</p>
<p>const char *pam_misc_conv_warn_line;</p>
<p>Used in conjunction with <i>pam_misc_conv_warn_time</i>, this variable is a pointer to the string that will be displayed when it becomes time to warn the user that the timeout is approaching. Its default value is a translated version of “...Time is running out...”, but this can be changed by the application prior to passing control to <i>Linux-PAM</i>.</p>
<p>time_t pam_misc_conv_die_time;</p>
<p>This variable contains the <i>time</i> (as returned by <b><a href="/docs/linux/man/2-time/">time</a></b>(2)) that the will time out. By default it has the value 0, which indicates that the conversation function will not timeout. The application may set its value to sometime in the future, but this should be done prior to passing control to the <i>Linux-PAM</i> library.</p>
<p>const char *pam_misc_conv_die_line;</p>
<p>Used in conjunction with <i>pam_misc_conv_die_time</i>, this variable is a pointer to the string that will be displayed when the conversation times out. Its default value is a translated version of “...Sorry, your time is up!”, but this can be changed by the application prior to passing control to <i>Linux-PAM</i>.</p>
<p>int pam_misc_conv_died;</p>
<p>Following a return from the <i>Linux-PAM</i> library, the value of this variable indicates whether the conversation has timed out. A value of 1 indicates the time-out occurred.</p>
<p>The following two function pointers are available for supporting binary prompts in the conversation function. They are optimized for the current incarnation of the <b>libpamc</b> library and are subject to change.</p>
<p>int (*pam_binary_handler_fn)(void *appdata, pamc_bp_t *prompt_p);</p>
<p>This function pointer is initialized to NULL but can be filled with a function that provides machine-machine (hidden) message exchange. It is intended for use with hidden authentication protocols such as RSA or Diffie-Hellman key exchanges. (This is still under development.)</p>
<p>int (*pam_binary_handler_free)(void *appdata, pamc_bp_t *delete_me);</p>
<p>This function pointer is initialized to <b>PAM_BP_RENEW(delete_me, 0, 0)</b>, but can be redefined as desired by the application.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>misc_conv</b> function is part of the <b>libpam_misc</b> Library and not defined in any standard.</p>
