---
title: "curl_multi_wakeup(3)"
name: "curl_multi_wakeup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_wakeup/"
description: "curl_multi_wakeup – wake up a sleeping curl_multi_poll call"
---

<p>curl_multi_wakeup – wake up a sleeping curl_multi_poll call</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_wakeup(CURLM *multi_handle);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be called from any thread and it wakes up a sleeping <i>curl_multi_poll(3)</i> call that is currently (or is about to be) waiting for activity or a timeout.</p>
<p>If the function is called when there is no <i>curl_multi_poll(3)</i> call, it causes the next call to return immediately.</p>
<p>Calling this function only guarantees to wake up the current (or the next if there is no current) <i>curl_multi_poll(3)</i> call, which means it is possible that multiple calls to this function wake up the same waiting operation.</p>
<p>This function has no effect on <i><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a>(3)</i> calls.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>extern int time_to_die(void);
extern int set_something_to_signal_thread_1_to_exit(void);
extern int decide_to_stop_thread1();
int main(void)
{
  CURL *easy;
  CURLM *multi = curl_multi_init();
  int still_running;
  easy = curl_easy_init();
  /* add the individual easy handle */
  curl_multi_add_handle(multi, easy);
  /* this is thread 1 */
  do {
    CURLMcode mresult;
    int numfds;
    mresult = curl_multi_perform(multi, &amp;still_running);
    if(mresult == CURLM_OK) {
      /* wait for activity, timeout or wakeup */
      mresult = curl_multi_poll(multi, NULL, 0, 10000, &amp;numfds);
    }
    if(time_to_die())
      return 1;
  } while(still_running);
  curl_multi_remove_handle(multi, easy);
  /* this is thread 2 */
  if(decide_to_stop_thread1()) {
    set_something_to_signal_thread_1_to_exit();
    curl_multi_wakeup(multi);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.68.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>curl_multi_poll</b>(3), <b><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a></b>(3)</p>
