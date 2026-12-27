---
title: "pyinstrument(1)"
name: "pyinstrument"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyinstrument/"
description: "pyinstrument – pyinstrument 5.1.2"
---

<p>pyinstrument – pyinstrument 5.1.2</p> <h2>PYINSTRUMENT</h2>
<p>[image: Screenshot] [image] <br/> &lt;https://github.com/joerick/pyinstrument/raw/main/docs/img/screenshot.jpg&gt;</p>
<p>Pyinstrument is a Python profiler. A profiler is a tool to help you optimize your code - make it faster. To get the biggest speed increase you should focus on the slowest part of your program &lt;https://en.wikipedia.org/wiki/Amdahl%27s_law&gt;. Pyinstrument helps you find it!</p> <p>☕️ Not sure where to start? Check out this video tutorial from calmcode.io &lt;https://calmcode.io/pyinstrument/introduction.html&gt;!</p><h2>USER GUIDE</h2> <h3>Installation</h3> 
<pre>pip install pyinstrument
</pre>
<p>Pyinstrument supports Python 3.8+.</p> <h3>Profile a Python script</h3>
<p>Call Pyinstrument directly from the command line. Instead of writing <b>python3 script.py</b>, type <b>pyinstrument script.py</b>. Your script will run as normal, and at the end (or when you press <b>^C</b>), Pyinstrument will output a colored summary showing where most of the time was spent.</p>
<p>Here are the options you can use:</p> 
<pre>Usage: pyinstrument [options] scriptfile [arg] ...
Options:
  --version             show program's version number and exit
  -h, --help            show this help message and exit
  --load=FILENAME       instead of running a script, load a profile session
                        from a pyisession file
  --load-prev=IDENTIFIER
                        instead of running a script, load a previous profile
                        session as specified by an identifier
  -m MODULE             run library module as a script, like 'python -m
                        module'
  -c PROGRAM            program passed in as string, like 'python -c &quot;...&quot;'
  --from-path           (POSIX only) instead of the working directory, look
                        for scriptfile in the PATH environment variable
  -o OUTFILE, --outfile=OUTFILE
                        save to &lt;outfile&gt;
  -r RENDERER, --renderer=RENDERER
                        how the report should be rendered. One of: 'text',
                        'html', 'json', 'speedscope', 'pyisession', 'pstats',
                        or python import path to a renderer class. Defaults to
                        the appropriate format for the extension if OUTFILE is
                        given, otherwise, defaults to 'text'.
  -p RENDER_OPTION, --render-option=RENDER_OPTION
                        options to pass to the renderer, in the format
                        'flag_name' or 'option_name=option_value'. For
                        example, to set the option 'time', pass '-p
                        time=percent_of_total'. To pass multiple options, use
                        the -p option multiple times. You can set processor
                        options using dot-syntax, like '-p
                        processor_options.filter_threshold=0'. option_value is
                        parsed as a JSON value or a string.
  -t, --timeline        render as a timeline - preserve ordering and don't
                        condense repeated calls
  --target-description=TARGET_DESCRIPTION
                        description text to display in the report. The
                        placeholder '{args}' may be used to include the CLI
                        arguments passed to the target script, including the
                        script name. Default: 'Program: {args}'
  --hide=EXPR           glob-style pattern matching the file paths whose
                        frames to hide. Defaults to hiding non-application
                        code
  --hide-regex=REGEX    regex matching the file paths whose frames to hide.
                        Useful if --hide doesn't give enough control.
  --show=EXPR           glob-style pattern matching the file paths whose
                        frames to show, regardless of --hide or --hide-regex.
                        For example, use --show '*/&lt;library&gt;/*' to show frames
                        within a library that would otherwise be hidden.
  --show-regex=REGEX    regex matching the file paths whose frames to always
                        show. Useful if --show doesn't give enough control.
  --show-all            show everything
  --unicode             (text renderer only) force unicode text output
  --no-unicode          (text renderer only) force ascii text output
  --color               (text renderer only) force ansi color text output
  --no-color            (text renderer only) force no color text output
  -i INTERVAL, --interval=INTERVAL
                        Minimum time, in seconds, between each stack sample.
                        Smaller values allow resolving shorter duration
                        function calls but incur a greater runtime and memory
                        consumption overhead. For longer running scripts,
                        setting a larger interval reduces the memory
                        consumption required to store the stack samples.
  --use-timing-thread   Use a separate thread to time the interval between
                        stack samples. This can reduce the overhead of
                        sampling on some systems.
</pre>
<p><b>Protip:</b> <b>-r html</b> will give you a interactive profile report as HTML - you can really explore this way!</p> <h3>Profile a Python CLI command</h3>
<p>For profiling an installed Python script via the &quot;console_script&quot; entry point &lt;https://packaging.python.org/en/latest/specifications/entry-points/#use-for-scripts&gt;, call Pyinstrument directly from the command line with the <b>--from-path</b> flag. Instead of writing <b>cli-script</b>, type <b>pyinstrument --from-path cli-script</b>. Your script will run as normal, and at the end (or when you press <b>^C</b>), Pyinstrument will output a colored summary showing where most of the time was spent.</p> <h3>Profile a specific chunk of code</h3>
<p>Pyinstrument also has a Python API. You can use a with-block, like this:</p> 
<pre>import pyinstrument
with pyinstrument.profile():
    # code you want to profile
</pre>
<p>Or you can decorate a function/method, like this:</p> 
<pre>import pyinstrument
@pyinstrument.profile()
def my_function():
    # code you want to profile
</pre>
<p>There's also a lower-level API called Profiler, that's more flexible:</p> 
<pre>from pyinstrument import Profiler
profiler = Profiler()
profiler.start()
# code you want to profile
profiler.stop()
profiler.print()
</pre>
<p>If you get &quot;No samples were recorded.&quot; because your code executed in under 1ms, hooray! If you <b>still</b> want to instrument the code, set an interval value smaller than the default 0.001 (1 millisecond) like this:</p> 
<pre>pyinstrument.profile(interval=0.0001)
# or,
profiler = Profiler(interval=0.0001)
...
</pre>
<p>Experiment with the interval value to see different depths, but keep in mind that smaller intervals could affect the performance overhead of profiling.</p>
<p><b>Protip:</b> To explore the profile in a web browser, use <b>profiler.open_in_browser()</b>. To save this HTML for later, use <b>profiler.output_html()</b>.</p> <h3>Profile code in Jupyter/IPython</h3>
<p>Via IPython magics &lt;https://ipython.readthedocs.io/en/stable/interactive/magics.html&gt;, you can profile a line or a cell in IPython or Jupyter.</p>
<p>Example:</p> 
<pre>%load_ext pyinstrument
</pre>

<pre>%%pyinstrument
import time
def a():
    b()
    c()
def b():
    d()
def c():
    d()
def d():
    e()
def e():
    time.sleep(1)
a()
</pre>
<p>To customize options, see <b>%%pyinstrument??</b>.</p> <h3>Profile a web request in Django</h3>
<p>To profile Django web requests, add <b>pyinstrument.middleware.ProfilerMiddleware</b> to <b>MIDDLEWARE</b> in your <b>settings.py</b>.</p>
<p><b>Profile specific request</b></p>
<p>Once installed, add <b>?profile</b> to the end of a request URL to activate the profiler. Your request will run as normal, but instead of getting the response, you'll get pyinstrument's analysis of the request in a web page.</p>
<p><b>Save all requests to a directory</b></p>
<p>If you're writing an API, it's not easy to change the URL when you want to profile something. In this case, add <b>PYINSTRUMENT_PROFILE_DIR = 'profiles'</b> to your <b>settings.py</b>. Pyinstrument will profile every request and save the HTML output to the folder <b>profiles</b> in your working directory.</p>
<p><b>Custom file name by string</b></p>
<p>You can further customize the filename by adding <b>PYINSTRUMENT_FILENAME</b> to <b>settings.py</b>, default value is <b>&quot;{total_time:.3f}s {path} {timestamp:.0f}.{ext}&quot;</b>.</p>
<p><b>Custom file name by callback function</b></p>
<p>For more control you can provide a callback function by adding <b>PYINSTRUMENT_FILENAME_CALLBACK</b> to <b>settings.py</b>, that returns a filename as a string.</p> 
<pre>def get_pyinstrument_filename(request, session, renderer):
    path = request.get_full_path().replace(&quot;/&quot;, &quot;_&quot;)[:100]
    ext = renderer.output_file_extension
    filename = f&quot;{request.method}_{session.duration}{path}.{ext}&quot;
    return filename
PYINSTRUMENT_FILENAME_CALLBACK = get_pyinstrument_filename
</pre>
<p>(This callback takes precedence over <b>PYINSTRUMENT_FILENAME</b>).</p>
<p><b>Control shown profiling page</b></p>
<p>If you want to show the profiling page depending on the request you can define <b>PYINSTRUMENT_SHOW_CALLBACK</b> as dotted path to a function used for determining whether the page should show or not. You can provide your own function callback(request) which returns True or False in your settings.py.</p> 
<pre>def custom_show_pyinstrument(request):
    return request.user.is_superuser
PYINSTRUMENT_SHOW_CALLBACK = &quot;%s.custom_show_pyinstrument&quot; % __name__
</pre>
<p>You can configure the profile output type using setting's variable <b>PYINSTRUMENT_PROFILE_DIR_RENDERER</b>. Default value is <b>pyinstrument.renderers.HTMLRenderer</b>. The supported renderers are <b>pyinstrument.renderers.JSONRenderer</b>, <b>pyinstrument.renderers.HTMLRenderer</b>, <b>pyinstrument.renderers.SpeedscopeRenderer</b>.</p>
<p><b>Set a custom interval</b></p>
<p>You can configure the sampling interval using setting's variable <b>PYINSTRUMENT_INTERVAL</b>. Default value is 0.001.</p> <h3>Profile a web request in Flask</h3>
<p>A simple setup to profile a Flask application is the following:</p> 
<pre>from flask import Flask, g, make_response, request
from pyinstrument import Profiler
app = Flask(__name__)
@app.before_request
def before_request():
    if &quot;profile&quot; in request.args:
        g.profiler = Profiler()
        g.profiler.start()
@app.after_request
def after_request(response):
    if not hasattr(g, &quot;profiler&quot;):
        return response
    g.profiler.stop()
    output_html = g.profiler.output_html()
    return make_response(output_html)
</pre>
<p>This will check for the <b>?profile</b> query param on each request and if found, it starts profiling. After each request where the profiler was running it creates the html output and returns that instead of the actual response.</p> <h3>Profile a web request in FastAPI</h3>
<p>To profile call stacks in FastAPI, you can write a middleware extension for pyinstrument.</p>
<p><b>Caution:</b></p> <p>Only <b>async</b> path operation functions are profiled with this approach. Routes that are defined without <b>async def</b> are executed in a separate execution thread, and therefore not profiled by this approach. See issue #257 &lt;https://github.com/joerick/pyinstrument/issues/257&gt; and FastAPI Concurrency and async / await &lt;https://fastapi.tiangolo.com/async/&gt; for more information.</p><p>Create an async function and decorate with <b>app.middleware('http')</b> where app is the name of your FastAPI application instance.</p>
<p>Make sure you configure a setting to only make this available when required.</p> 
<pre>from fastapi import Request
from fastapi.responses import HTMLResponse
from pyinstrument import Profiler
PROFILING = True  # Set this from a settings model
if PROFILING:
    @app.middleware(&quot;http&quot;)
    async def profile_request(request: Request, call_next):
        profiling = request.query_params.get(&quot;profile&quot;, False)
        if profiling:
            profiler = Profiler()
            profiler.start()
            await call_next(request)
            profiler.stop()
            return HTMLResponse(profiler.output_html())
        else:
            return await call_next(request)
</pre>
<p>To invoke, make any request to your application with the GET parameter <b>profile=1</b> and it will print the HTML result from pyinstrument.</p> <h3>Profile a web request in Falcon</h3>
<p>For profile call stacks in Falcon, you can write a middleware extension using pyinstrument.</p>
<p>Create a middleware class and start the profiler at <b>process_request</b> and stop it at <b>process_response</b>. The middleware can be added to the app.</p>
<p>Make sure you configure a setting to only make this available when required.</p> 
<pre>from pyinstrument import Profiler
import falcon
class ProfilerMiddleware:
    def __init__(self, interval=0.01):
        self.profiler = Profiler(interval=interval)
    def process_request(self, req, resp):
        self.profiler.start()
    def process_response(self, req, resp, resource, req_succeeded):
        self.profiler.stop()
        self.profiler.open_in_browser()
PROFILING = True  # Set this from a settings model
app = falcon.App()
if PROFILING:
    app.add_middleware(ProfilerMiddleware())
</pre>
<p>To invoke, make any request to your application and it launch a new window printing the HTML result from pyinstrument.</p> <h3>Profile a web request in Litestar</h3>
<p>Minimal application setup allowing request profiling.</p>
<p>The middleware overrides the response to return a profiling report in HTML format.</p> 
<pre>from __future__ import annotations
from asyncio import sleep
from litestar import Litestar, get
from litestar.middleware import MiddlewareProtocol
from litestar.types import ASGIApp, Message, Receive, Scope, Send
from pyinstrument import Profiler
class ProfilingMiddleware(MiddlewareProtocol):
    def __init__(self, app: ASGIApp) -&gt; None:
        super().__init__(app)  # type: ignore
        self.app = app
    async def __call__(self, scope: Scope, receive: Receive, send: Send) -&gt; None:
        profiler = Profiler(interval=0.001, async_mode=&quot;enabled&quot;)
        profiler.start()
        profile_html: str | None = None
        async def send_wrapper(message: Message) -&gt; None:
            if message[&quot;type&quot;] == &quot;http.response.start&quot;:
                profiler.stop()
                nonlocal profile_html
                profile_html = profiler.output_html()
                message[&quot;headers&quot;] = [
                    (b&quot;content-type&quot;, b&quot;text/html; charset=utf-8&quot;),
                    (b&quot;content-length&quot;, str(len(profile_html)).encode()),
                ]
            elif message[&quot;type&quot;] == &quot;http.response.body&quot;:
                assert profile_html is not None
                message[&quot;body&quot;] = profile_html.encode()
            await send(message)
        await self.app(scope, receive, send_wrapper)
@get(&quot;/&quot;)
async def index() -&gt; str:
    await sleep(1)
    return &quot;Hello, world!&quot;
app = Litestar(
    route_handlers=[index],
    middleware=[ProfilingMiddleware],
)
</pre>
<p>To invoke, make any request to your application and it will return the HTML result from pyinstrument instead of your application's response.</p> <h3>Profile a web request in aiohttp.web</h3>
<p>You can use a simple middleware to profile aiohttp web server requests with Pyinstrument:</p> 
<pre>from aiohttp import web
from pyinstrument import Profiler
@web.middleware
async def profiler_middleware(request, handler):
    with Profiler() as p:
        await handler(request)
    return web.Response(text=p.output_html(), content_type=&quot;text/html&quot;)
app = web.Application(middlewares=(profiler_middleware,))
</pre>
<p>Pyinstrument's HTML output will be returned as response, showing the profiling result of each request.</p>
<p>Make use of aiohttp.web development CLI feature to isolate configurations and make sure profiling is only enabled when needed:</p> 
<pre>...
def dev_app(argv):
    app = web.Application(middlewares=(profiler_middleware,))
    app.add_routes(routes)
    return app # for development
if __name__ == '__main__':
    app = web.Application()
    app.add_routes(routes)
    web.run_app(...) # for deployment
</pre>

<pre>python3 -m aiohttp.web app:dev_app # develop with profiling and debug enabled
python3 ./app.py # run app without profiling
</pre>
<h3>Profile Pytest tests</h3>
<p>Pyinstrument can be invoked via the command-line to run pytest, giving you a consolidated report for the test suite.</p> 
<pre>pyinstrument -m pytest [pytest-args...]
</pre>
<p>Or, to instrument specific tests, create and auto-use fixture in <b>conftest.py</b> in your test folder:</p> 
<pre>from pathlib import Path
import pytest
from pyinstrument import Profiler
TESTS_ROOT = Path.cwd()
@pytest.fixture(autouse=True)
def auto_profile(request):
    PROFILE_ROOT = (TESTS_ROOT / &quot;.profiles&quot;)
    # Turn profiling on
    profiler = Profiler()
    profiler.start()
    yield  # Run test
    profiler.stop()
    PROFILE_ROOT.mkdir(exist_ok=True)
    results_file = PROFILE_ROOT / f&quot;{request.node.name}.html&quot;
    profiler.write_html(results_file)
</pre>
<p>This will generate a HTML file for each test node in your test suite inside the <b>.profiles</b> directory.</p> <h3>Profile something else?</h3>
<p>I'd love to have more ways to profile using Pyinstrument - e.g. other web frameworks. PRs are encouraged!</p> <h2>HOW IT WORKS</h2>
<p>Pyinstrument interrupts the program every 1ms[1] and records the entire stack at that point. It does this using a C extension and <b>PyEval_SetProfile</b>, but only taking readings every 1ms. Check out this blog post &lt;http://joerick.me/posts/2017/12/15/pyinstrument-20/&gt; for more info.</p>
<p>You might be surprised at how few samples make up a report, but don't worry, it won't decrease accuracy. The default interval of 1ms is a lower bound for recording a stackframe, but if there is a long time spent in a single function call, it will be recorded at the end of that call. So effectively those samples were 'bunched up' and recorded at the end.</p> <h3>Statistical profiling (not tracing)</h3>
<p>Pyinstrument is a statistical profiler - it doesn't track every function call that your program makes. Instead, it's recording the call stack every 1ms.</p>
<p>That gives some advantages over other profilers. Firstly, statistical profilers are much lower-overhead than tracing profilers.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Django template render × 4000</td> <td>Overhead</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Base</td> <td style="border-right-style: solid;"><b>████████████████ </b> 0.33s</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pyinstrument</td> <td style="border-right-style: solid;"><b>████████████████████ </b> 0.43s</td> <td>30%</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">cProfile</td> <td style="border-right-style: solid;"><b>█████████████████████████████ </b> 0.61s</td> <td>84%</td> </tr> <tr> <td style="border-right-style: solid;">profile</td> <td style="border-right-style: solid;"><b>██████████████████████████████████...██</b> 6.79s</td> <td>2057%</td> </tr>
</table>
<p>But low overhead is also important because it can distort the results. When using a tracing profiler, code that makes a lot of Python function calls invokes the profiler a lot, making it slower. This distorts the results, and might lead you to optimise the wrong part of your program!</p> <h3>Full-stack recording</h3>
<p>The standard Python profilers <b>profile</b> &lt;http://docs.python.org/2/library/profile.html#module-profile&gt; and <b>cProfile</b> &lt;http://docs.python.org/2/library/profile.html#module-cProfile&gt; show you a big list of functions, ordered by the time spent in each function. This is great, but it can be difficult to interpret <i>why</i> those functions are getting called. It's more helpful to know why those functions are called, and which parts of user code were involved.</p>
<p>For example, let's say I want to figure out why a web request in Django is slow. If I use cProfile, I might get this:</p> 
<pre>151940 function calls (147672 primitive calls) in 1.696 seconds
   Ordered by: cumulative time
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    1.696    1.696 profile:0(&lt;code object &lt;module&gt; at 0x1053d6a30, file &quot;./manage.py&quot;, line 2&gt;)
        1    0.001    0.001    1.693    1.693 manage.py:2(&lt;module&gt;)
        1    0.000    0.000    1.586    1.586 __init__.py:394(execute_from_command_line)
        1    0.000    0.000    1.586    1.586 __init__.py:350(execute)
        1    0.000    0.000    1.142    1.142 __init__.py:254(fetch_command)
       43    0.013    0.000    1.124    0.026 __init__.py:1(&lt;module&gt;)
      388    0.008    0.000    1.062    0.003 re.py:226(_compile)
      158    0.005    0.000    1.048    0.007 sre_compile.py:496(compile)
        1    0.001    0.001    1.042    1.042 __init__.py:78(get_commands)
      153    0.001    0.000    1.036    0.007 re.py:188(compile)
  106/102    0.001    0.000    1.030    0.010 __init__.py:52(__getattr__)
        1    0.000    0.000    1.029    1.029 __init__.py:31(_setup)
        1    0.000    0.000    1.021    1.021 __init__.py:57(_configure_logging)
        2    0.002    0.001    1.011    0.505 log.py:1(&lt;module&gt;)
</pre>
<p>It's often hard to understand how your own code relates to these traces.</p>
<p>Pyinstrument records the entire stack, so tracking expensive calls is much easier. It also hides library frames by default, letting you focus on your app/module is affecting performance.</p> 
<pre>  _     ._   __/__   _ _  _  _ _/_   Recorded: 14:53:35  Samples:  131
 /_//_/// /_\ / //_// / //_'/ //    Duration: 3.131     CPU time: 0.195
/   _/                    v3.0.0b3
Program: examples/django_example/manage.py runserver --nothreading --noreload
3.131 &lt;module&gt;  manage.py:2
└─ 3.118 execute_from_command_line  django/core/management/__init__.py:378
      [473 frames hidden]  django, socketserver, selectors, wsgi...
         2.836 select  selectors.py:365
         0.126 _get_response  django/core/handlers/base.py:96
         └─ 0.126 hello_world  django_example/views.py:4
</pre>
<h3>'Wall-clock' time (not CPU time)</h3>
<p>Pyinstrument records duration using 'wall-clock' time. When you're writing a program that downloads data, reads files, and talks to databases, all that time is <i>included</i> in the tracked time by pyinstrument.</p>
<p>That's really important when debugging performance problems, since Python is often used as a 'glue' language between other services. The problem might not be in your program, but you should still be able to find why it's slow.</p> <h3>Async profiling</h3>
<p>pyinstrument can profile async programs that use <b>async</b> and <b>await</b>. This async support works by tracking the 'context' of execution, as provided by the built-in contextvars &lt;https://docs.python.org/3/library/contextvars.html&gt; module.</p>
<p>When you start a Profiler with the <b>async_mode</b> <b>enabled</b> or <b>strict</b> (not <b>disabled</b>), that Profiler is attached to the current async context.</p>
<p>When profiling, pyinstrument keeps an eye on the context. When execution exits the context, it captures the <b>await</b> stack that caused the context to exit. Any time spent outside the context is attributed to the that halted execution of the <b>await</b>.</p>
<p>Async contexts are inherited, so tasks started when a profiler is active are also profiled.</p>
<p>[image: Async context inheritance] [image]</p>

<p>pyinstrument supports async mode with Asyncio and Trio, other <b>async</b>/<b>await</b> frameworks should work as long as they use contextvars &lt;https://docs.python.org/3/library/contextvars.html&gt;.</p>
<p>Greenlet &lt;https://pypi.org/project/greenlet/&gt; doesn't use <b>async</b> and <b>await</b>, and alters the Python stack during execution, so is not fully supported. However, because greenlet also supports contextvars &lt;https://docs.python.org/3/library/contextvars.html&gt;, we can limit profiling to one green thread, using <b>strict</b> mode. In <b>strict</b> mode, whenever your green thread is halted the time will be tracked in an <b>&lt;out-of-context&gt;</b> frame. Alternatively, if you want to see what's happening when your green thread is halted, you can use <b>async_mode='disabled'</b> - just be aware that readouts might be misleading if multiple tasks are running concurrently.</p>

<p> <br/> ----</p>

<dl> 
<dt>[1]</dt> 
<dd>Or, your configured <b>interval</b>.</dd>
</dl> <h2>API REFERENCE</h2> <h3>Command line interface</h3>
<p><b>pyinstrument</b> works just like <b>python</b>, on the command line, so you can call your scripts like <b>pyinstrument script.py</b> or <b>pyinstrument -m my_module</b>.</p>
<p>When your script ends, or when you kill it with <b>ctrl-c</b>, pyinstrument will print a profile report to the console.</p> 
<pre>Usage: pyinstrument [options] scriptfile [arg] ...
Options:
  --version             show program's version number and exit
  -h, --help            show this help message and exit
  --load=FILENAME       instead of running a script, load a profile session
                        from a pyisession file
  --load-prev=IDENTIFIER
                        instead of running a script, load a previous profile
                        session as specified by an identifier
  -m MODULE             run library module as a script, like 'python -m
                        module'
  -c PROGRAM            program passed in as string, like 'python -c &quot;...&quot;'
  --from-path           (POSIX only) instead of the working directory, look
                        for scriptfile in the PATH environment variable
  -o OUTFILE, --outfile=OUTFILE
                        save to &lt;outfile&gt;
  -r RENDERER, --renderer=RENDERER
                        how the report should be rendered. One of: 'text',
                        'html', 'json', 'speedscope', 'pyisession', 'pstats',
                        or python import path to a renderer class. Defaults to
                        the appropriate format for the extension if OUTFILE is
                        given, otherwise, defaults to 'text'.
  -p RENDER_OPTION, --render-option=RENDER_OPTION
                        options to pass to the renderer, in the format
                        'flag_name' or 'option_name=option_value'. For
                        example, to set the option 'time', pass '-p
                        time=percent_of_total'. To pass multiple options, use
                        the -p option multiple times. You can set processor
                        options using dot-syntax, like '-p
                        processor_options.filter_threshold=0'. option_value is
                        parsed as a JSON value or a string.
  -t, --timeline        render as a timeline - preserve ordering and don't
                        condense repeated calls
  --target-description=TARGET_DESCRIPTION
                        description text to display in the report. The
                        placeholder '{args}' may be used to include the CLI
                        arguments passed to the target script, including the
                        script name. Default: 'Program: {args}'
  --hide=EXPR           glob-style pattern matching the file paths whose
                        frames to hide. Defaults to hiding non-application
                        code
  --hide-regex=REGEX    regex matching the file paths whose frames to hide.
                        Useful if --hide doesn't give enough control.
  --show=EXPR           glob-style pattern matching the file paths whose
                        frames to show, regardless of --hide or --hide-regex.
                        For example, use --show '*/&lt;library&gt;/*' to show frames
                        within a library that would otherwise be hidden.
  --show-regex=REGEX    regex matching the file paths whose frames to always
                        show. Useful if --show doesn't give enough control.
  --show-all            show everything
  --unicode             (text renderer only) force unicode text output
  --no-unicode          (text renderer only) force ascii text output
  --color               (text renderer only) force ansi color text output
  --no-color            (text renderer only) force no color text output
  -i INTERVAL, --interval=INTERVAL
                        Minimum time, in seconds, between each stack sample.
                        Smaller values allow resolving shorter duration
                        function calls but incur a greater runtime and memory
                        consumption overhead. For longer running scripts,
                        setting a larger interval reduces the memory
                        consumption required to store the stack samples.
  --use-timing-thread   Use a separate thread to time the interval between
                        stack samples. This can reduce the overhead of
                        sampling on some systems.
</pre>
<h3>Python API</h3>
<p>The Python API is also available, for calling pyinstrument directly from Python and writing integrations with with other tools.</p> <h3>The <b>profile</b> function</h3>
<p>For example:</p> 
<pre>with pyinstrument.profile():
    time.sleep(1)
</pre>
<p>This will print something like:</p> 
<pre>pyinstrument ........................................
.
.  Block at testfile.py:2
.
.  1.000 &lt;module&gt;  testfile.py:1
.  └─ 1.000 sleep  &lt;built-in&gt;
.
.....................................................
</pre>
<p>You can also use it as a function/method decorator, like this:</p> 
<pre>@pyinstrument.profile()
def my_function():
    time.sleep(1)
</pre>
<dl> 
<dt><b>pyinstrument.profile(*, interval=0.001, async_mode='disabled', use_timing_thread=None, renderer=None, target_description=None)</b></dt> 
<dd>Creates a context-manager or function decorator object, which profiles the given code and prints the output to stdout. <p>The <i>interval</i>, <i>async_mode</i> and <i>use_timing_thread</i> parameters are passed through to the underlying <b>pyinstrument.Profiler</b> object.</p> <p>You can pass a renderer to customise the output. By default, it uses a <b>ConsoleRenderer</b> with <i>short_mode</i> set.</p> </dd>
</dl><h3>The Profiler object</h3> <dl> 
<dt><b>class pyinstrument.Profiler(interval=0.001, async_mode='enabled', use_timing_thread=None)</b></dt> 
<dd>The profiler - this is the main way to use pyinstrument. <p>Note the profiling will not start until <b>start()</b> is called.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>interval</b> (<i>float</i>) -- See <b>interval</b>.</li> <li><b>async_mode</b> (<i>AsyncMode</i>) -- See <b>async_mode</b>.</li> <li><b>use_timing_thread</b> (<i>bool</i><i> | </i><i>None</i>) -- If True, the profiler will use a separate thread to keep track of time. This is useful if you're on a system where getting the time has significant overhead.</li>
</ul>

<dl> 
<dt><b>property interval: float</b></dt> 
<dd>The minimum time, in seconds, between each stack sample. This translates into the resolution of the sampling.</dd>
</dl>

<dl> 
<dt><b>property async_mode: str</b></dt> 
<dd>Configures how this Profiler tracks time in a program that uses async/await.</dd>
</dl> <dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>When this profiler sees an <b>await</b>, time is logged in the function that awaited, rather than observing other coroutines or the event loop.</dd> 
<dt><b><b>disabled</b></b></dt> 
<dd>This profiler doesn't attempt to track <b>await</b>. In a program that uses async/await, this will interleave other coroutines and event loop machinery in the profile. Use this option if async support is causing issues in your use case, or if you want to run multiple profilers at once.</dd> 
<dt><b><b>strict</b></b></dt> 
<dd>Instructs the profiler to only profile the current async context &lt;https://docs.python.org/3/library/contextvars.html&gt;. Frames that are observed in another context are ignored, tracked instead as <b>&lt;out-of-context&gt;</b>.</dd>
</dl>

<dl> 
<dt><b>property last_session: Session | None</b></dt> 
<dd>The previous session recorded by the Profiler.</dd>
</dl>

<dl> 
<dt><b>start(caller_frame=None, target_description=None)</b></dt> 
<dd>Instructs the profiler to start - to begin observing the program's execution and recording frames. <p>The normal way to invoke <b>start()</b> is with a new instance, but you can restart a Profiler that was previously running, too. The sessions are combined.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>caller_frame</b> (<i>FrameType</i><i> | </i><i>None</i>) -- <p>Set this to override the default behaviour of treating the caller of <b>start()</b> as the 'start_call_stack' - the instigator of the profile. Most renderers will trim the 'root' from the call stack up to this frame, to present a simpler output.</p> <p>You might want to set this to <b>inspect.currentframe().f_back</b> if you are writing a library that wraps pyinstrument.</p>  </dd>
</dl>

<dl> 
<dt><b>stop()</b></dt> 
<dd>Stops the profiler observing, and sets <b>last_session</b> to the captured session.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>The captured session.</dd> 
<dt><b>Return type</b></dt> 
<dd><i>Session</i></dd>
</dl>

<dl> 
<dt><b>property is_running</b></dt> 
<dd>Returns <i>True</i> if this profiler is running - i.e. observing the program execution.</dd>
</dl>

<dl> 
<dt><b>reset()</b></dt> 
<dd>Resets the Profiler, clearing the <i>last_session</i>.</dd>
</dl>

<dl> 
<dt><b>__enter__()</b></dt> 
<dd>Context manager support. <p>Profilers can be used in <i>with</i> blocks! See this example:</p> </dd>
</dl> 
<pre>with Profiler() as p:
    # your code here...
    do_some_work()
# profiling has ended. let's print the output.
p.print()
</pre>

<dl> 
<dt><b>print(file=sys.stdout, *, unicode=None, color=None, show_all=False, timeline=False, time='seconds', flat=False, flat_time='self', short_mode=False, processor_options=None)</b></dt> 
<dd>Print the captured profile to the console, as rendered by <b>renderers.ConsoleRenderer</b></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>file</b> (<i>IO</i><i>[</i><i>str</i><i>]</i>) -- the IO stream to write to. Could be a file descriptor or sys.stdout, sys.stderr. Defaults to sys.stdout.</dd>
</dl>
<p>See <b>renderers.ConsoleRenderer</b> for the other parameters.</p>

<dl> 
<dt><b>output_text(unicode=False, color=False, show_all=False, timeline=False, time='seconds', flat=False, flat_time='self', short_mode=False, processor_options=None)</b></dt> 
<dd>Return the profile output as text, as rendered by <b>ConsoleRenderer</b> <p>See <b>renderers.ConsoleRenderer</b> for parameter description.</p> </dd>
</dl>

<dl> 
<dt><b>output_html(resample_interval=None)</b></dt> 
<dd>Return the profile output as HTML, as rendered by <b>HTMLRenderer</b> <p>See <b>renderers.HTMLRenderer</b> for parameter description.</p> </dd>
</dl>

<dl> 
<dt><b>write_html(path, timeline=False, show_all=False, resample_interval=None)</b></dt> 
<dd>Writes the profile output as HTML to a file, as rendered by <b>HTMLRenderer</b></dd>
</dl>

<dl> 
<dt><b>open_in_browser(timeline=False, resample_interval=None)</b></dt> 
<dd>Opens the last profile session in your web browser.</dd>
</dl>

<dl> 
<dt><b>output(renderer)</b></dt> 
<dd>Returns the last profile session, as rendered by <b>renderer</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>renderer</b> (<i>Renderer</i>) -- The renderer to use.</dd>
</dl>
<h3>Sessions</h3> <dl> 
<dt><b>class pyinstrument.session.Session</b></dt> 
<dd>Represents a profile session, contains the data collected during a profile session.</dd>
</dl>

<dl> 
<dt><b>static load(filename)</b></dt> 
<dd>Load a previously saved session from disk.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>filename</b> (<i>str</i><i> | </i><i>PathLike</i><i>[</i><i>str</i><i>]</i>) -- The path to load from.</dd> 
<dt><b>Return type</b></dt> 
<dd>Session</dd>
</dl>

<dl> 
<dt><b>save(filename)</b></dt> 
<dd>Saves a Session object to disk, in a JSON format.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>filename</b> (<i>str</i><i> | </i><i>PathLike</i><i>[</i><i>str</i><i>]</i>) -- The path to save to. Using the <b>.pyisession</b> extension is recommended.</dd>
</dl>

<dl> 
<dt><b>static combine(session1, session2)</b></dt> 
<dd>Combines two <b>Session</b> objects. <p>Sessions that are joined in this way probably shouldn't be interpreted as timelines, because the samples are simply concatenated. But aggregate views (the default) of this data will work.</p> </dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>Session</dd>
</dl>

<dl> 
<dt><b>root_frame(trim_stem=True)</b></dt> 
<dd>Parses the internal frame records and returns a tree of <b>Frame</b> objects. This object can be rendered using a <b>Renderer</b> object.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>A <b>Frame</b> object, or None if the session is empty.</dd>
</dl>

<dl> 
<dt><b>shorten_path(path)</b></dt> 
<dd>Shorten a path to a more readable form, relative to sys_path. Used by Frame.short_file_path.</dd>
</dl>

<dl> 
<dt><b>resample(interval)</b></dt> 
<dd>Returns a new Session object with frame records resampled to the given interval.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>interval</b> (<i>float</i>) -- The desired sampling interval in seconds.</dd> 
<dt><b>Return type</b></dt> 
<dd>Session</dd>
</dl>
<h3>Renderers</h3>
<p>Renderers transform a tree of <b>Frame</b> objects into some form of output.</p>
<p>Rendering has two steps:</p> <dl> 
<dt>1.</dt> 
<dd>First, the renderer will 'preprocess' the Frame tree, applying each processor in the <b>processor</b> property, in turn.</dd> 
<dt>2.</dt> 
<dd>The resulting tree is rendered into the desired format.</dd>
</dl><p>Therefore, rendering can be customised by changing the <b>processors</b> property. For example, you can disable time-aggregation (making the profile into a timeline) by removing <b>aggregate_repeated_calls()</b>.</p> <dl> 
<dt><b>class pyinstrument.renderers.FrameRenderer(show_all=False, timeline=False, processor_options=None)</b></dt> 
<dd>An abstract base class for renderers that process Frame objects using processor functions. Provides a common interface to manipulate the processors before rendering.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>show_all</b> (<i>bool</i>) -- Don't hide or filter frames - show everything that pyinstrument captures.</li> <li><b>timeline</b> (<i>bool</i>) -- Instead of aggregating time, leave the samples in chronological order.</li> <li><b>processor_options</b> (<i>dict</i><i>[</i><i>str</i><i>, </i><i>Any</i><i>]</i>) -- A dictionary of processor options.</li>
</ul>

<dl> 
<dt><b>processors: List[Callable[[...], Frame | None]]</b></dt> 
<dd>Processors installed on this renderer. This property is defined on the base class to provide a common way for users to add and manipulate them before calling <b>render()</b>.</dd>
</dl>

<dl> 
<dt><b>processor_options: dict[str, Any]</b></dt> 
<dd>Dictionary containing processor options, passed to each processor.</dd>
</dl>

<dl> 
<dt><b>default_processors()</b></dt> 
<dd>Return a list of processors that this renderer uses by default.</dd>
</dl>

<dl> 
<dt><b>render(session)</b></dt> 
<dd>Return a string that contains the rendered form of <i>frame</i>.</dd>
</dl>
<dl> 
<dt><b>class pyinstrument.renderers.ConsoleRenderer(show_all=False, timeline=False, processor_options=None, unicode=False, color=False, flat=False, time='seconds', flat_time='self', short_mode=False)</b></dt> 
<dd>Produces text-based output, suitable for text files or ANSI-compatible consoles.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>unicode</b> (<i>bool</i>) -- Use unicode, like box-drawing characters in the output.</li> <li><b>color</b> (<i>bool</i>) -- Enable color support, using ANSI color sequences.</li> <li><b>flat</b> (<i>bool</i>) -- Display a flat profile instead of a call graph.</li> <li><b>time</b> (<i>LiteralStr</i><i>[</i><i>'seconds'</i><i>, </i><i>'percent_of_total'</i><i>]</i>) -- How to display the duration of each frame - <b>'seconds'</b> or <b>'percent_of_total'</b></li> <li><b>flat_time</b> (<i>FlatTimeMode</i>) -- Show <b>'self'</b> time or <b>'total'</b> time (including children) in flat profile.</li> <li><b>short_mode</b> (<i>bool</i>) -- Display a short version of the output.</li> <li><b>show_all</b> (<i>bool</i>) -- See <b>FrameRenderer</b>.</li> <li><b>timeline</b> (<i>bool</i>) -- See <b>FrameRenderer</b>.</li> <li><b>processor_options</b> (<i>dict</i><i>[</i><i>str</i><i>, </i><i>Any</i><i>]</i>) -- See <b>FrameRenderer</b>.</li>
</ul>
<dl> 
<dt><b>class pyinstrument.renderers.HTMLRenderer</b></dt> 
<dd>Renders a rich, interactive web page, as a string of HTML.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>resample_interval</b> (<i>float</i><i> | </i><i>None</i>) -- Controls how the renderer deals with very large sessions. The typically struggles with sessions of more than 100,000 samples. If the session has more samples than this number, it will be automatically resampled to a coarser interval. You can control this interval with this parameter. If None (the default), the interval will be chosen automatically. Setting this to 0 disables resampling.</dd>
</dl>

<dl> 
<dt><b>preprocessors: List[Callable[[...], Frame | None]]</b></dt> 
<dd>Preprocessors installed on this renderer. This property is similar to <b>FrameRenderer.processors</b>, but all pyinstrument's processing is done in the webapp, so these are only used to modify the JSON data sent to the webapp. For example, you might want to use preprocessors to remove unneeded frames from the data to reduce the size of the HTML file.</dd>
</dl>

<dl> 
<dt><b>preprocessor_options: dict[str, Any]</b></dt> 
<dd>Options to pass to the preprocessors, like <b>FrameRenderer.processor_options</b>.</dd>
</dl>
<dl> 
<dt><b>class pyinstrument.renderers.JSONRenderer(**kwargs)</b></dt> 
<dd>Outputs a tree of JSON, containing processed frames.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>show_all</b> -- Don't hide or filter frames - show everything that pyinstrument captures.</li> <li><b>timeline</b> -- Instead of aggregating time, leave the samples in chronological order.</li> <li><b>processor_options</b> -- A dictionary of processor options.</li>
</ul>
<dl> 
<dt><b>class pyinstrument.renderers.SpeedscopeRenderer(**kwargs)</b></dt> 
<dd>Outputs a tree of JSON conforming to the speedscope schema documented at <p>wiki: &lt;https://github.com/jlfwong/speedscope/wiki/Importing-from-custom-sources&gt; schema: &lt;https://www.speedscope.app/file-format-schema.json&gt; spec: &lt;https://github.com/jlfwong/speedscope/blob/main/src/lib/file-format-spec.ts&gt; example: &lt;https://github.com/jlfwong/speedscope/blob/main/sample/profiles/speedscope/0.0.1/simple.speedscope.json&gt;</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>show_all</b> -- Don't hide or filter frames - show everything that pyinstrument captures.</li> <li><b>timeline</b> -- Instead of aggregating time, leave the samples in chronological order.</li> <li><b>processor_options</b> -- A dictionary of processor options.</li>
</ul>
<h3>Processors</h3>
<p>Processors are functions that take a Frame object, and mutate the tree to perform some task.</p>
<p>They can mutate the tree in-place, but also can change the root frame, they should always be called like:</p> 
<pre>frame = processor(frame, options=...)
</pre>
<dl> 
<dt><b>pyinstrument.processors.remove_importlib(frame, options)</b></dt> 
<dd>Removes <b>&lt;frozen importlib._bootstrap</b> frames that clutter the output.</dd>
</dl>
<dl> 
<dt><b>pyinstrument.processors.remove_tracebackhide(frame, options)</b></dt> 
<dd>Removes frames that have set a local <i>__tracebackhide__</i> (e.g. <i>__tracebackhide__ = True</i>), to hide them from the output.</dd>
</dl>
<dl> 
<dt><b>pyinstrument.processors.aggregate_repeated_calls(frame, options)</b></dt> 
<dd>Converts a timeline into a time-aggregate summary. <p>Adds together calls along the same call stack, so that repeated calls appear as the same frame. Removes time-linearity - frames are sorted according to total time spent.</p> <p>Useful for outputs that display a summary of execution (e.g. text and html outputs)</p> </dd>
</dl>
<dl> 
<dt><b>pyinstrument.processors.group_library_frames_processor(frame, options)</b></dt> 
<dd>Groups frames that should be hidden into <b>FrameGroup</b> objects, according to <b>hide_regex</b> and <b>show_regex</b> in the options dict, as applied to the file path of the source code of the frame. If both match, 'show' has precedence. Options:</dd>
</dl> <dl> 
<dt><b><b>hide_regex</b></b></dt> 
<dd>regular expression, which if matches the file path, hides the frame in a frame group.</dd> 
<dt><b><b>show_regex</b></b></dt> 
<dd>regular expression, which if matches the file path, ensures the frame is not hidden</dd>
</dl>
<p>Single frames are not grouped, there must be at least two frames in a group.</p>
<dl> 
<dt><b>pyinstrument.processors.merge_consecutive_self_time(frame, options, recursive=True)</b></dt> 
<dd>Combines consecutive 'self time' frames.</dd>
</dl>
<dl> 
<dt><b>pyinstrument.processors.remove_unnecessary_self_time_nodes(frame, options)</b></dt> 
<dd>When a frame has only one child, and that is a self-time frame, remove that node and move the time to parent, since it's unnecessary - it clutters the output and offers no additional information.</dd>
</dl>
<dl> 
<dt><b>pyinstrument.processors.remove_irrelevant_nodes(frame, options, total_time=None)</b></dt> 
<dd>Remove nodes that represent less than e.g. 1% of the output. Options:</dd>
</dl> <dl> 
<dt><b><b>filter_threshold</b></b></dt> 
<dd>sets the minimum duration of a frame to be included in the output. Default: 0.01.</dd>
</dl>
<dl> 
<dt><b>pyinstrument.processors.remove_first_pyinstrument_frames_processor(frame, options)</b></dt> 
<dd>The first few frames when using the command line are the __main__ of pyinstrument, the eval, and the 'runpy' module. I want to remove that from the output.</dd>
</dl>
<h3>Internals notes</h3>
<p>Frames are recorded by the Profiler in a time-linear fashion. While profiling, the profiler builds a list of frame stacks, with the frames having in format:</p> 
<pre>function_name &lt;null&gt; filename &lt;null&gt; function_line_number
</pre>
<p>When profiling is complete, this list is turned into a tree structure of Frame objects. This tree contains all the information as gathered by the profiler, suitable for a flame render.</p> <h3>Frame objects, the call tree, and processors</h3>
<p>The frames are assembled to a call tree by the profiler session. The time-linearity is retained at this stage.</p>
<p>Before rendering, the call tree is then fed through a sequence of 'processors' to transform the tree for output.</p>
<p>The most interesting is <b>aggregate_repeated_calls</b>, which combines different instances of function calls into the same frame. This is intuitive as a summary of where time was spent during execution.</p>
<p>The rest of the processors focus on removing or hiding irrelevant Frames from the output.</p> <h3>Self time frames vs. frame.self_time</h3>
<p>Self time nodes exist to record time spent in a node, but not in its children. But normal frame objects can have self_time too. Why? frame.self_time is used to store the self_time of any nodes that were removed during processing.</p> <h2>INDICES AND TABLES</h2> <ul> <li>Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Joe Rickerby</p> <h2>Copyright</h2>
<p>2021, Joe Rickerby</p>
