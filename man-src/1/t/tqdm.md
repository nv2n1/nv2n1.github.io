---
title: "tqdm(1)"
name: "tqdm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tqdm/"
description: "tqdm – fast, extensible progress bar for Python and CLI"
---

<p>tqdm – fast, extensible progress bar for Python and CLI</p> <h2>SYNOPSIS</h2>
<pre><code>tqdm [options]</code></pre><h2>DESCRIPTION</h2>
<p>See <a href="https://github.com/tqdm/tqdm">https://github.com/tqdm/tqdm</a>. Can be used as a pipe:</p>
<dl> 
 
<dd> <pre>$ <i># count lines of code</i>
$ cat *.py <b>|</b> tqdm <b>|</b> wc -l
327it [00:00, 981773.38it/s]
327
$ <i># find all files</i>
$ find . -name &quot;*.py&quot; <b>|</b> tqdm <b>|</b> wc -l
432it [00:00, 833842.30it/s]
432
<i># ... and more info</i>
$ find . -name '*.py' -exec wc -l \{} \; \
  <b>|</b> tqdm --total 432 --unit files --desc counting \
  <b>|</b> awk '{ sum += $1 }; END { print sum }'
counting: 100%<b>|</b>█████████<b>|</b> 432/432 [00:00&lt;00:00, 794361.83files/s]
131998
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print this help and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Print version and exit.</dd> 
<dt>--desc=<i>desc</i></dt> 
<dd>str, optional. Prefix for the progress bar.</dd> 
<dt>--total=<i>total</i></dt> 
<dd>int or float, optional. The number of expected iterations. If unspecified, len(iterable) is used if possible. If float(“inf”) or as a last resort, only basic progress statistics are displayed (no ETA, no progress bar). If gui is True and this parameter needs subsequent updating, specify an initial arbitrary large positive number, e.g. 9e9.</dd> 
<dt>--leave</dt> 
<dd>bool, optional. If [default: True], keeps all traces of the progress bar upon termination of iteration. If None, will leave only if position is 0.</dd> 
<dt>--ncols=<i>ncols</i></dt> 
<dd>int, optional. The width of the entire output message. If specified, dynamically resizes the progress bar to stay within this bound. If unspecified, attempts to use environment width. The fallback is a meter width of 10 and no limit for the counter and statistics. If 0, will not print any meter (only stats).</dd> 
<dt>--mininterval=<i>mininterval</i></dt> 
<dd>float, optional. Minimum progress display update interval [default: 0.1] seconds.</dd> 
<dt>--maxinterval=<i>maxinterval</i></dt> 
<dd>float, optional. Maximum progress display update interval [default: 10] seconds. Automatically adjusts miniters to correspond to mininterval after long display update lag. Only works if dynamic_miniters or monitor thread is enabled.</dd> 
<dt>--miniters=<i>miniters</i></dt> 
<dd>int or float, optional. Minimum progress display update interval, in iterations. If 0 and dynamic_miniters, will automatically adjust to equal mininterval (more CPU efficient, good for tight loops). If &gt; 0, will skip display of specified number of iterations. Tweak this and mininterval to get very efficient loops. If your progress is erratic with both fast and slow iterations (network, skipping items, etc) you should set miniters=1.</dd> 
<dt>--ascii=<i>ascii</i></dt> 
<dd>bool or str, optional. If unspecified or False, use unicode (smooth blocks) to fill the meter. The fallback is to use ASCII characters ” 123456789#“.</dd> 
<dt>--disable</dt> 
<dd>bool, optional. Whether to disable the entire progress bar wrapper [default: False]. If set to None, disable on non-TTY.</dd> 
<dt>--unit=<i>unit</i></dt> 
<dd>str, optional. String that will be used to define the unit of each iteration [default: it].</dd> 
<dt>--unit-scale=<i>unit_scale</i></dt> 
<dd>bool or int or float, optional. If 1 or True, the number of iterations will be reduced/scaled automatically and a metric prefix following the International System of Units standard will be added (kilo, mega, etc.) [default: False]. If any other non-zero number, will scale total and n.</dd> 
<dt>--dynamic-ncols</dt> 
<dd>bool, optional. If set, constantly alters ncols and nrows to the environment (allowing for window resizes) [default: False].</dd> 
<dt>--smoothing=<i>smoothing</i></dt> 
<dd>float, optional. Exponential moving average smoothing factor for speed estimates (ignored in GUI mode). Ranges from 0 (average speed) to 1 (current/instantaneous speed) [default: 0.3].</dd> 
<dt>--bar-format=<i>bar_format</i></dt> 
<dd>str, optional. Specify a custom bar string formatting. May impact performance. [default: `{l_bar}{bar}{r_bar}'], where l_bar=`{desc}: {percentage:3.0f}%|' and r_bar=`| {n_fmt}/{total_fmt} [{elapsed}&lt;{remaining}, ’ ’{rate_fmt}{postfix}]' Possible vars: l_bar, bar, r_bar, n, n_fmt, total, total_fmt, percentage, elapsed, elapsed_s, ncols, nrows, desc, unit, rate, rate_fmt, rate_noinv, rate_noinv_fmt, rate_inv, rate_inv_fmt, postfix, unit_divisor, remaining, remaining_s, eta. Note that a trailing “:” is automatically removed after {desc} if the latter is empty.</dd> 
<dt>--initial=<i>initial</i></dt> 
<dd>int or float, optional. The initial counter value. Useful when restarting a progress bar [default: 0]. If using float, consider specifying {n:.3f} or similar in bar_format, or specifying unit_scale.</dd> 
<dt>--position=<i>position</i></dt> 
<dd>int, optional. Specify the line offset to print this bar (starting from 0) Automatic if unspecified. Useful to manage multiple bars at once (eg, from threads).</dd> 
<dt>--postfix=<i>postfix</i></dt> 
<dd>dict or *, optional. Specify additional stats to display at the end of the bar. Calls set_postfix(**postfix) if possible (dict).</dd> 
<dt>--unit-divisor=<i>unit_divisor</i></dt> 
<dd>float, optional. [default: 1000], ignored unless unit_scale is True.</dd> 
<dt>--write-bytes</dt> 
<dd>bool, optional. Whether to write bytes. If (default: False) will write unicode.</dd> 
<dt>--lock-args=<i>lock_args</i></dt> 
<dd>tuple, optional. Passed to refresh for intermediate output (initialisation, iterating, and updating).</dd> 
<dt>--nrows=<i>nrows</i></dt> 
<dd>int, optional. The screen height. If specified, hides nested bars outside this bound. If unspecified, attempts to use environment height. The fallback is 20.</dd> 
<dt>--colour=<i>colour</i></dt> 
<dd>str, optional. Bar colour (e.g. `green', `#00ff00').</dd> 
<dt>--delay=<i>delay</i></dt> 
<dd>float, optional. Don’t display until [default: 0] seconds have elapsed.</dd> 
<dt>--delim=<i>delim</i></dt> 
<dd>chr, optional. Delimiting character [default: `\n']. Use `\0' for null. N.B.: on Windows systems, Python converts `\n' to `\r\n'.</dd> 
<dt>--buf-size=<i>buf_size</i></dt> 
<dd>int, optional. String buffer size in bytes [default: 256] used when delim is specified.</dd> 
<dt>--bytes</dt> 
<dd>bool, optional. If true, will count bytes, ignore delim, and default unit_scale to True, unit_divisor to 1024, and unit to `B'.</dd> 
<dt>--tee</dt> 
<dd>bool, optional. If true, passes stdin to both stderr and stdout.</dd> 
<dt>--update</dt> 
<dd>bool, optional. If true, will treat input as newly elapsed iterations, i.e. numbers to pass to update(). Note that this is slow (~2e5 it/s) since every input must be decoded as a number.</dd> 
<dt>--update-to</dt> 
<dd>bool, optional. If true, will treat input as total elapsed iterations, i.e. numbers to assign to self.n. Note that this is slow (~2e5 it/s) since every input must be decoded as a number.</dd> 
<dt>--null</dt> 
<dd>bool, optional. If true, will discard input (no stdout).</dd> 
<dt>--manpath=<i>manpath</i></dt> 
<dd>str, optional. Directory in which to install tqdm man pages.</dd> 
<dt>--comppath=<i>comppath</i></dt> 
<dd>str, optional. Directory in which to place tqdm completion.</dd> 
<dt>--log=<i>log</i></dt> 
<dd>str, optional. CRITICAL|FATAL|ERROR|WARN(ING)|[default: `INFO']|DEBUG|NOTSET.</dd>
</dl> <h2>AUTHORS</h2>
<p>tqdm developers <a href="https://github.com/tqdm">https://github.com/tqdm</a>.</p>
