"""مولّد تلقائياً — مكتبة jupyterlab_git لـ APL.

مكتبة jupyterlab_git للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyterlab_git، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTERLAB_GIT_FUNCS = {
    "جوبيتيرلاب_جيت_جوبيتير_لاب_جيت": "jupyterlab_git.JupyterLabGit",
    "جوبيتيرلاب_جيت_هاندليرس_SSH_هاندلير": "jupyterlab_git.handlers.SSHHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_أضف_كل_ونتراكيد_هاندلير": "jupyterlab_git.handlers.GitAddAllUntrackedHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_أضف_كل_ونتراكيد_هاندلير_بوست": "jupyterlab_git.handlers.GitAddAllUntrackedHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_أضف_كل_ونستاجيد_هاندلير": "jupyterlab_git.handlers.GitAddAllUnstagedHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_أضف_كل_ونستاجيد_هاندلير_بوست": "jupyterlab_git.handlers.GitAddAllUnstagedHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_أضف_هاندلير": "jupyterlab_git.handlers.GitAddHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_أضف_هاندلير_بوست": "jupyterlab_git.handlers.GitAddHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_إعداد_هاندلير": "jupyterlab_git.handlers.GitConfigHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_إعداد_هاندلير_بوست": "jupyterlab_git.handlers.GitConfigHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_احذف_كوميت_هاندلير": "jupyterlab_git.handlers.GitDeleteCommitHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_احذف_كوميت_هاندلير_بوست": "jupyterlab_git.handlers.GitDeleteCommitHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_برانتش_احذف_هاندلير": "jupyterlab_git.handlers.GitBranchDeleteHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_برانتش_احذف_هاندلير_بوست": "jupyterlab_git.handlers.GitBranchDeleteHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_برانتش_هاندلير": "jupyterlab_git.handlers.GitBranchHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_برانتش_هاندلير_بوست": "jupyterlab_git.handlers.GitBranchHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_بوش_هاندلير": "jupyterlab_git.handlers.GitPushHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_بوش_هاندلير_بوست": "jupyterlab_git.handlers.GitPushHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_بول_هاندلير": "jupyterlab_git.handlers.GitPullHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_بول_هاندلير_بوست": "jupyterlab_git.handlers.GitPullHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تاج_تشيكاوت_هاندلير": "jupyterlab_git.handlers.GitTagCheckoutHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تاج_تشيكاوت_هاندلير_بوست": "jupyterlab_git.handlers.GitTagCheckoutHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تاج_هاندلير": "jupyterlab_git.handlers.GitTagHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تاج_هاندلير_بوست": "jupyterlab_git.handlers.GitTagHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تشانجيد_فيليس_هاندلير": "jupyterlab_git.handlers.GitChangedFilesHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تشانجيد_فيليس_هاندلير_بوست": "jupyterlab_git.handlers.GitChangedFilesHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تشيك_نوتيبوكس_هاندلير": "jupyterlab_git.handlers.GitCheckNotebooksHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تشيك_نوتيبوكس_هاندلير_جلب": "jupyterlab_git.handlers.GitCheckNotebooksHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تشيكاوت_هاندلير": "jupyterlab_git.handlers.GitCheckoutHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_تشيكاوت_هاندلير_بوست": "jupyterlab_git.handlers.GitCheckoutHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_جديد_تاج_هاندلير": "jupyterlab_git.handlers.GitNewTagHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_جديد_تاج_هاندلير_بوست": "jupyterlab_git.handlers.GitNewTagHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ديتيليد_سجل_هاندلير": "jupyterlab_git.handlers.GitDetailedLogHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ديتيليد_سجل_هاندلير_بوست": "jupyterlab_git.handlers.GitDetailedLogHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ديف_نوتيبوك_هاندلير": "jupyterlab_git.handlers.GitDiffNotebookHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ديف_نوتيبوك_هاندلير_بوست": "jupyterlab_git.handlers.GitDiffNotebookHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ديف_هاندلير": "jupyterlab_git.handlers.GitDiffHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ديف_هاندلير_بوست": "jupyterlab_git.handlers.GitDiffHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريباس_هاندلير": "jupyterlab_git.handlers.GitRebaseHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريباس_هاندلير_بوست": "jupyterlab_git.handlers.GitRebaseHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريسيت_إلى_كوميت_هاندلير": "jupyterlab_git.handlers.GitResetToCommitHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريسيت_إلى_كوميت_هاندلير_بوست": "jupyterlab_git.handlers.GitResetToCommitHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريسيت_هاندلير": "jupyterlab_git.handlers.GitResetHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريسيت_هاندلير_بوست": "jupyterlab_git.handlers.GitResetHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريموت_أضف_هاندلير": "jupyterlab_git.handlers.GitRemoteAddHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريموت_أضف_هاندلير_بوست": "jupyterlab_git.handlers.GitRemoteAddHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريموت_احذف_هاندلير": "jupyterlab_git.handlers.GitRemoteRemoveHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريموت_احذف_هاندلير_احذف": "jupyterlab_git.handlers.GitRemoteRemoveHandler.delete",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريموت_ديتيلس_شو_هاندلير": "jupyterlab_git.handlers.GitRemoteDetailsShowHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ريموت_ديتيلس_شو_هاندلير_جلب": "jupyterlab_git.handlers.GitRemoteDetailsShowHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاتوس_هاندلير": "jupyterlab_git.handlers.GitStatusHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاتوس_هاندلير_بوست": "jupyterlab_git.handlers.GitStatusHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_ابلي_هاندلير": "jupyterlab_git.handlers.GitStashApplyHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_ابلي_هاندلير_بوست": "jupyterlab_git.handlers.GitStashApplyHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_اسحب_هاندلير": "jupyterlab_git.handlers.GitStashPopHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_اسحب_هاندلير_بوست": "jupyterlab_git.handlers.GitStashPopHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_هاندلير": "jupyterlab_git.handlers.GitStashHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_هاندلير_احذف": "jupyterlab_git.handlers.GitStashHandler.delete",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_هاندلير_بوست": "jupyterlab_git.handlers.GitStashHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستاش_هاندلير_جلب": "jupyterlab_git.handlers.GitStashHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستريب_نوتيبوكس_هاندلير": "jupyterlab_git.handlers.GitStripNotebooksHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ستريب_نوتيبوكس_هاندلير_بوست": "jupyterlab_git.handlers.GitStripNotebooksHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_سجل_هاندلير": "jupyterlab_git.handlers.GitLogHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_سجل_هاندلير_بوست": "jupyterlab_git.handlers.GitLogHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_سوبمودوليس_هاندلير": "jupyterlab_git.handlers.GitSubmodulesHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_سوبمودوليس_هاندلير_جلب": "jupyterlab_git.handlers.GitSubmodulesHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_سيتينجس_هاندلير": "jupyterlab_git.handlers.GitSettingsHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_سيتينجس_هاندلير_جلب": "jupyterlab_git.handlers.GitSettingsHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_شو_بريفيكس_هاندلير": "jupyterlab_git.handlers.GitShowPrefixHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_شو_بريفيكس_هاندلير_بوست": "jupyterlab_git.handlers.GitShowPrefixHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_شو_توب_ليفيل_هاندلير": "jupyterlab_git.handlers.GitShowTopLevelHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_شو_توب_ليفيل_هاندلير_بوست": "jupyterlab_git.handlers.GitShowTopLevelHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_فيتش_هاندلير": "jupyterlab_git.handlers.GitFetchHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_فيتش_هاندلير_بوست": "jupyterlab_git.handlers.GitFetchHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_كلون_هاندلير": "jupyterlab_git.handlers.GitCloneHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_كلون_هاندلير_بوست": "jupyterlab_git.handlers.GitCloneHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_كوميت_هاندلير": "jupyterlab_git.handlers.GitCommitHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_كوميت_هاندلير_بوست": "jupyterlab_git.handlers.GitCommitHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_كونتينت_هاندلير": "jupyterlab_git.handlers.GitContentHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_كونتينت_هاندلير_بوست": "jupyterlab_git.handlers.GitContentHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ميرج_هاندلير": "jupyterlab_git.handlers.GitMergeHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ميرج_هاندلير_بوست": "jupyterlab_git.handlers.GitMergeHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_هاندلير": "jupyterlab_git.handlers.GitHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_هاندلير_بريبار": "jupyterlab_git.handlers.GitHandler.prepare",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_هاندلير_هاندل_جيت_خطأ": "jupyterlab_git.handlers.GitHandler.handle_git_error",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_هاندلير_ورل_2_لوكالباث": "jupyterlab_git.handlers.GitHandler.url2localpath",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_وبستريم_هاندلير": "jupyterlab_git.handlers.GitUpstreamHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_وبستريم_هاندلير_بوست": "jupyterlab_git.handlers.GitUpstreamHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_يجنور_هاندلير": "jupyterlab_git.handlers.GitIgnoreHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_يجنور_هاندلير_بوست": "jupyterlab_git.handlers.GitIgnoreHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_يجنور_هاندلير_جلب": "jupyterlab_git.handlers.GitIgnoreHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ينيت_هاندلير": "jupyterlab_git.handlers.GitInitHandler",
    "جوبيتيرلاب_جيت_هاندليرس_جيت_ينيت_هاندلير_بوست": "jupyterlab_git.handlers.GitInitHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_ريجيكت_خيار_ينجيكتيون": "jupyterlab_git.handlers.reject_option_injection",
    "جوبيتيرلاب_جيت_هاندليرس_سش_هوست_هاندلير": "jupyterlab_git.handlers.SshHostHandler",
    "جوبيتيرلاب_جيت_هاندليرس_سش_هوست_هاندلير_بوست": "jupyterlab_git.handlers.SshHostHandler.post",
    "جوبيتيرلاب_جيت_هاندليرس_سش_هوست_هاندلير_جلب": "jupyterlab_git.handlers.SshHostHandler.get",
    "جوبيتيرلاب_جيت_هاندليرس_سيتوب_هاندليرس": "jupyterlab_git.handlers.setup_handlers",
}

JUPYTERLAB_GIT_CONSTS = {
    "جوبيتيرلاب_جيت_هاندليرس_SSH_AUTH_ريساورك": "jupyterlab_git.handlers.SSH_AUTH_RESOURCE",
    "جوبيتيرلاب_جيت_هاندليرس_افتراضي_ريموت_NAME": "jupyterlab_git.handlers.DEFAULT_REMOTE_NAME",
    "جوبيتيرلاب_جيت_هاندليرس_ناميسباك": "jupyterlab_git.handlers.NAMESPACE",
}

IMPORT_MODULES = ['jupyterlab_git', 'jupyterlab_git.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:jupyterlab_git)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTERLAB_GIT_HELP = [
    "# jupyterlab_git - مكتبة jupyterlab_git للغة APL",
]

_JUPYTERLAB_GIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyterlab_git_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTERLAB_GIT_CONSTS:
        return JUPYTERLAB_GIT_CONSTS[word]
    if word in JUPYTERLAB_GIT_FUNCS:
        return JUPYTERLAB_GIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTERLAB_GIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTERLAB_GIT_TOKEN.sub(_jupyterlab_git_replace, text)
