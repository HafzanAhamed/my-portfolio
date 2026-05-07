import importlib.util
import sys
from pathlib import Path


def load_create_app():
    package_dir = Path(__file__).resolve().parent / 'app'
    init_file = package_dir / '__init__.py'
    spec = importlib.util.spec_from_file_location(
        'portfolio_app',
        init_file,
        submodule_search_locations=[str(package_dir)],
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.create_app


create_app = load_create_app()
app = create_app()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
