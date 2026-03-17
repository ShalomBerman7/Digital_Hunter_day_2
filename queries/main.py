from fastapi import FastAPI
import dal

app = FastAPI(title='Digital Hunter')


@app.get('/1/movement_alerts')
def get_movement_alerts():
    return dal.get_movement_alerts()


@app.get('/2')
def analysis_of_collection_sources():
    return dal.analysis_of_collection_sources()


@app.get('/3')
def finding_new_targets():
    return dal.finding_new_targets()


@app.get('/4')
def identifying_awakened_sleeping_cells():
    return dal.identifying_awakened_sleeping_cells()


@app.get('/5/{id}')
def visualization_of_a_target_trajectory(id):
    return dal.visualization_of_a_target_trajectory(id)